import socket
import sys
import getopt
import subprocess
import threading


# Needed Variables
listen=False
command=False
upload=False
execute=""
upload_destination=""
target=""
port=0


def handle_client(client_socket):
    global upload
    global execute
    global command
    
    if len(upload_destination):
        file_buffer=""
        while True:
            data=client_socket.recv(1024)
            if not data :
                break
            else:
                buffer+=data
                
        try :
            file_descriiptor=open(upload_destination,'wb')
            file_descriiptor.write(buffer)
            file_descriiptor.close()
            client_socket.send(f"Successfully saved file to {upload_destination}")
        except: 
            client_socket.send(f"Failed to save file to {upload_destination}")
            
            
        if len(execute):
            output=run_command(execute)
            client_socket.send(output)
            
        if command:
            while True:
                client_socket.send("<BHP:#> ")
                cmd_buffer = ""
                while "\n" not in cmd_buffer:
                    cmd_buffer += client_socket.recv(1024)
                
                # send back the command output
                response = run_command(cmd_buffer)
                # send back the response
                client_socket.send(response)
                        
        
def run_command(commad):
    commad=commad.strip()
    try:
        output=subprocess.run(commad,shell=True,capture_output=True,text=True,stderr=subprocess.STDOUT)
    except:
        output="Falid to execute command"
        
    return output


def server_loop():
    global target
    
    if not len(target) :
        target="0.0.0.0"
        
    server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    server.bind((target,port))
    server.listen(5)
    while True:
        client_socket,addr=server.accept()
        client_thread=threading.Thread(target=handle_client,args=(client_socket,))
        client_thread.start()
             
             
def client_sender(buffer):
    client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    try:
        client.connect((target,port))
        if len(buffer):
            client.send(buffer)
        while True :
            recv_len=1
            response=""
            while recv_len :
                data=client.recv(4096)
                recv_len=len(data)
                response+=data
                if recv_len < 4096:
                    break
                
            print(response.decode('utf-8'))
            buffer =input("")
            buffer+="\n"
            client.send(buffer)
    except :
        print("[*] Exception! Exiting.")
        client.close()
            

def usage():
    print("Netcat Tool")
    print("")
    print("Usage: netcat -t XXX.XXX.XXX.XXX -p XXXX")
    print("-l --listen                    -listen for [host][port] \nincoming conication")
    print("-e --execute=file_to_run       -exexute the given file upon")
    print("-c --command                   -inizilize command shell")
    print("-u --upload=destination        -upload value file ")
    print("")
    print("")
    print("netcat -t 192.168.0.1 -p 5555 -l -c")
    print("netcat -t 192.168.0.1 -p 5555 -l -u=c:\\target")
    print("netcat -t 192.168.0.1 -p 5555 -l -e=c:\\target")
    sys.exit(0)
    
    
def main():
    global listen
    global port
    global execute
    global command
    global upload_destination
    global target
    if not len(sys.argv):
        usage()
        
    try:
        opts,args=getopt.getopt(sys.argv[1:],"hle:cu:t:p:",["help","listen","execute","target","port","command","upload"])
        
    except getopt.GetoptError as ee:
        print(ee)
        usage()
        
    for key,value in opts:
        if key in ("-h","--help"):
           usage()
        elif key in ("-l","--listen"):
            listen = True
        elif key in ("-e", "--execute"):
            execute = value
        elif key in ("-c", "--commandshell"):
            command = True
        elif key in ("-u", "--upload"):
           upload_destination = value
        elif key in ("-t", "--target"):
            target = value
        elif key in ("-p", "--port"):
            port = int(value)
        else:
            assert False,"Unhandled Option"
            
    
    if not listen and len(target)>0 and port >0:
        # read in the buffer from the commandline
        # this will block, so send CTRL-D if not sending input
        # to stdin
        buffer = sys.stdin.read()
        # send data off
        client_sender(buffer)
        
    if  listen and len(target)>0 and port >0:
        server_loop()
        
        
if __name__=="__mian__":
    main()