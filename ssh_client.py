import paramiko
import subprocess

def ssh_command(ip,username,password,command):
    client=paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy)
    client.connect(ip,username=username,password=password)
    ssh_session=client.get_transport().open_session()
    if ssh_session.active:
        ssh_session.send(command)
        ssh_session.recv(1024)
        while True: 
            command = ssh_session.recv(1024)
            try :
                cmd_output=subprocess.run(command,shell=True,check=True)
                ssh_session.send(cmd_output)
            except Exception as e:
                print(str(e))
                
        client.close()
    return