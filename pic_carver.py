import re
import zlib
import cv2
import os
from scapy.all import rdpcap, TCP, UDP, SCTP


# Directories for storing images and detected faces
pictures_directory = "/home/justin/pic_carver/pictures"
faces_directory = "/home/justin/pic_carver/faces"
pcap_file = "bhp.pcap"

# Ensure directories exist
os.makedirs(pictures_directory, exist_ok=True)
os.makedirs(faces_directory, exist_ok=True)

def http_get_headers(http_payload):
    try:
        # Extract the HTTP headers portion
        headers_raw = http_payload[:http_payload.index(b"\r\n\r\n") + 2]

        # Parse headers using regex
        headers = dict(re.findall(rb"(?P<name>.*?): (?P<value>.*?)\r\n", headers_raw))
        
        # Decode headers from bytes to strings
        headers = {k.decode(): v.decode() for k, v in headers.items()}
        
    except ValueError:
        return None
    
    if "Content-Type" not in headers:
        return None
    
    return headers

def extract_image(headers, http_payload):
    image = None
    image_type = None

    try:
        if "image" in headers["Content-Type"]:
            image_type = headers["Content-Type"].split('/')[1]
            image = http_payload[http_payload.index(b"\r\n\r\n") + 4:]

            # Handle compression if present
            if "Content-Encoding" in headers:
                try:
                    if headers["Content-Encoding"] == "gzip":
                        image = zlib.decompress(image, 16 + zlib.MAX_WBITS)
                    elif headers["Content-Encoding"] == "deflate":
                        image = zlib.decompress(image)
                except zlib.error:
                    pass
    except (KeyError, ValueError):
        return None, None

    return image, image_type

def face_detect(path, file_name):
    img = cv2.imread(path)

    if img is None:
        return False  # Image file not found or unreadable

    cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_alt.xml")
    
    # Convert to grayscale for better accuracy in face detection
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Detect faces
    rects = cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=4, minSize=(20, 20))

    if len(rects) == 0:
        return False

    # Draw rectangles around detected faces
    for (x1, y1, w, h) in rects:
        x2, y2 = x1 + w, y1 + h
        cv2.rectangle(img, (x1, y1), (x2, y2), (127, 255, 0), 2)

    # Save the image with detected faces
    cv2.imwrite(f"{faces_directory}/{file_name}", img)
    
    return True

def http_assembler(pcap_file):
    carved_images = 0
    faces_detected = 0

    # Read the packet capture (pcap) file
    packets = rdpcap(pcap_file)
    sessions = packets.sessions()

    for session in sessions:
        http_payload = b""  # Use bytes instead of string

        for packet in sessions[session]:
            try:
                if packet.haslayer(TCP):
                    if packet[TCP].dport == 80 or packet[TCP].sport == 80:
                        http_payload += bytes(packet[TCP].payload)
            except AttributeError:
                continue

        headers = http_get_headers(http_payload)

        if headers is None:
            continue

        image, image_type = extract_image(headers, http_payload)

        if image is not None and image_type is not None:
            file_name = f"{pcap_file}-pic_carver_{carved_images}.{image_type}"
            image_path = f"{pictures_directory}/{file_name}"

            with open(image_path, "wb") as fd:
                fd.write(image)

            carved_images += 1

            try:
                if face_detect(image_path, file_name):
                    faces_detected += 1
            except Exception:
                pass

    return carved_images, faces_detected

carved_images, faces_detected = http_assembler(pcap_file)
print(f"Extracted: {carved_images} images")
print(f"Detected: {faces_detected} faces")
