import socket
import threading

def tcp_client(server_ip,port):
    with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as client:
        client.connect((server_ip,port))
        client.send("GET / HTTP/1.1\r\nHost: google.com\r\n\r\n")
        response=client.recv(4096)
        
#No Need For Connect Becouse Udp Is Connectless
def upd_client(server_ip,port):
    with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as clinet:
        clinet.sendto("GET / HTTP/1.1\r\nHost: google.com\r\n\r\n",(server_ip,port))
        response=clinet.recvfrom(4096)

def tcp_server(server_ip,port):
    with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as server:
        server.bind((server_ip,port))
        server.listen(5)
        print(f"[*] lisinting on IP {server_ip,port}")
        def handle_client(client_scoket):
            respose=client_scoket.recv(4096)
            print(f"[*] recived {respose}")
            client_scoket.send("ACK!")
            
        while True:
            client_scoket,client_address=server.accept()
            print(f"[*] Accpted connection from {client_scoket,client_address}")
            client_handler=threading.Thread(target=handle_client(client_scoket))
            client_handler.start()


if __name__=="__main__":
    bind_ip= "0.0.0.0",bind_port = 9999