import sys
import socket
import threading

def server_loop(local_host,local_port,remote_host,remote_port,receive_first):
    server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

    try:
        server.bind((local_host,local_port))
    except:
        print(f"[ !! ] Falied to listen to {local_host,local_port}")
        print(f"[ !! ] check for other socket")
        sys.exit(0)    
        
    print (f"[*] Listening on %s:%d" % (local_host,local_port))

    while True :
        client_socket,addr=server.accept()
        print ("[==>] Received incoming connection from %s:%d" %(addr[0],addr[1]))
        proxy_thread=threading.Thread(target=proxy_handler,args=(client_socket,remote_host,remote_port,receive_first))
        proxy_thread.start()
        
def proxy_handler(client_socket,remote_host,remote_port,receive_first):
    remote_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    remote_socket.connect((remote_host,remote_port))
    
    if receive_first:
        remote_buffer=receive_from(remote_socket)
        hexdump(remote_buffer) 
        response=response_handler(remote_buffer)
        if len(remote_buffer):
           print ("[<==] Sending %d bytes to localhost." % len(remote_buffer))
           client_socket.send(remote_buffer)
    
    while True :
        local_buffer=receive_from(client_socket)
        if local_buffer :
            print ("[==>] Received %d bytes from localhost." % len(local_buffer))
            hexdump(local_buffer)
            local_buffer = request_handler(local_buffer)   
            remote_socket.send(local_buffer)
            print("[==>] Sent to remote.")
        
        remote_buffer= receive_from(remote_socket)
        if len(remote_buffer):
            print ("[<==] Received %d bytes from remote." % len(remote_buffer))
            hexdump(remote_buffer)
            # send to our response handler
            remote_buffer = response_handler(remote_buffer)
            # send the response to the local socket
            client_socket.send(remote_buffer)
            print ("[<==] Sent to localhost." )     
        if not len(local_buffer) or not len(remote_buffer):
            client_socket.close()
            remote_socket.close()
            print ("[*] No more data. Closing connections.")
            break      

def request_handler(buffer):
    # perform packet modifications
    return buffer
def hexdump(src, length=16):
    result = []
    digits = 4 if isinstance(src, str) else 2  # Changed unicode to str for Python 3 compatibility
    for i in range(0, len(src), length):
        s = src[i:i+length]
        # Using f-string formatting for hexa
        hexa = b' '.join([f"{ord(x):0{digits}X}" for x in s])
        # Using f-string for text with handling non-printable characters
        text = b''.join([x if 0x20 <= ord(x) < 0x7F else b'.' for x in s])
        # Use f-string for the final formatted output
        result.append(f"{i:04X}{' ' * (length * (digits + 1) - len(hexa))}{hexa.decode()} {text.decode()}")
    
    print('\n'.join(result))

def response_handler(buffer):
    # perform packet modifications
    return buffer
def receive_from(remote_socket):
    buffer=""
    remote_socket.settimeout(2)
    while True:
        data=remote_socket.recv(4096)
        if not data:
            break
        buffer+=data
        
    return buffer

def main():
    if not len(sys.argv):
        print ("Usage: ./proxy.py [localhost] [localport] [remotehost] [remoteport] [receive_first]")
        print ("Example: ./proxy.py 127.0.0.1 9000 10.12.132.1 9000 True")
        sys.exit(0)
    local_host=sys.argv[1]
    local_port=int(sys.argv[2])
    
    remote_host=sys.argv[3]
    remote_port=int(sys.argv[4])
    
    recieve_first=sys.argv[5]
    
    if "True" in recieve_first:
        recieve_first=True 
    else :
        recieve_first= False
        
    server_loop(local_host,local_port,remote_host,remote_port,recieve_first)

    
    
if __name__=="__main__":
    main()
    
