import os
import struct
import socket
from ctypes import *
import threading
import time
from netaddr import IPNetwork

# Configuration
HOST = "192.168.1.9"
SUBNET = "192.168.1.0/24"
MAGIC_MESSAGE = b"PYTHONRULES!"  # UDP message in bytes

# IP Header Structure
class IP(Structure):
    _fields_ = [
        ("ihl", c_ubyte, 4),           # Header length (4 bits)
        ("version", c_ubyte, 4),       # Version (4 bits)
        ("tos", c_ubyte),              # Type of service
        ("len", c_ushort),             # Total length
        ("id", c_ushort),              # Identification
        ("offset", c_ushort),          # Fragment offset
        ("ttl", c_ubyte),              # Time to live
        ("protocol_num", c_ubyte),     # Protocol number
        ("checksum", c_ushort),        # Checksum
        ("src", c_uint32),             # Source address
        ("dst", c_uint32),             # Destination address
    ]

    def __new__(cls, socket_buffer=None):
        return cls.from_buffer_copy(socket_buffer)

    def __init__(self, socket_buffer=None):
        self.protocol_map = {1: "ICMP", 6: "TCP", 17: "UDP"}
        self.src_address = socket.inet_ntoa(struct.pack("<L", self.src))
        self.dst_address = socket.inet_ntoa(struct.pack("<L", self.dst))
        self.protocol = self.protocol_map.get(self.protocol_num, str(self.protocol_num))


# ICMP Header Structure
class ICMP(Structure):
    _fields_ = [
        ("type", c_ubyte),        # ICMP type
        ("code", c_ubyte),        # ICMP code
        ("checksum", c_ushort),   # Checksum
        ("unused", c_ushort),     # Unused field
        ("next_hop_mtu", c_ushort), # Next-hop MTU
    ]

    def __new__(cls, socket_buffer=None):
        return cls.from_buffer_copy(socket_buffer)


# Function to send UDP packets
def udp_sender(subnet, message):
    """
    Sends UDP packets to every IP in the subnet with the specified message.
    """
    time.sleep(5)  # Wait for sniffer to start
    sender = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    for ip in IPNetwork(subnet):
        try:
            sender.sendto(message, (str(ip), 65212))
        except Exception as e:
            print(f"Error sending packet to {ip}: {e}")


# Main sniffer setup
def main():
    if os.name == "nt":
        socket_protocol = socket.IPPROTO_IP
    else:
        socket_protocol = socket.IPPROTO_ICMP

    # Create a raw socket
    sniffer = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket_protocol)
    sniffer.bind((HOST, 0))
    sniffer.setsockopt(socket.IPPROTO_IP, socket.IP_HDRINCL, 1)

    # Enable promiscuous mode on Windows
    if os.name == "nt":
        sniffer.ioctl(socket.SIO_RCVALL, socket.RCVALL_ON)

    # Start the UDP sender in a thread
    threading.Thread(target=udp_sender, args=(SUBNET, MAGIC_MESSAGE), daemon=True).start()

    # Sniff packets
    try:
        while True:
            raw_buffer, addr = sniffer.recvfrom(65565)

            # Parse the IP header
            ip_header = IP(raw_buffer[:20])
            print(f"Protocol: {ip_header.protocol} {ip_header.src_address} -> {ip_header.dst_address}")

            # Parse ICMP packets
            if ip_header.protocol == "ICMP":
                offset = ip_header.ihl * 4
                buf = raw_buffer[offset:offset + sizeof(ICMP)]
                icmp_header = ICMP(buf)
                print(f"ICMP -> Type: {icmp_header.type}, Code: {icmp_header.code}")

    except KeyboardInterrupt:
        print("\nExiting program.")
        if os.name == "nt":
            sniffer.ioctl(socket.SIO_RCVALL, socket.RCVALL_OFF)


if __name__ == "__main__":
    main()
