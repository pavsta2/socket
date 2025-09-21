import socket
from config import LOCALHOST


def receive_data_stream(socket):
    data = ''
    while True:
        packet = socket.recv(1024)
        if not packet:
            break
        data += packet.decode()
    return data


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((LOCALHOST, 40404))
    s.sendall(b"GET / HTTP/1.1\r\nHost: localhost\r\n\r\n")
    time_and_date = receive_data_stream(s)
print(time_and_date)
