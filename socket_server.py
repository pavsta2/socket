import socket
from http import HTTPStatus
from config import LOCALHOST

end_of_stream = '\r\n\r\n'


def handle_client(connection):
    client_data = ''
    with connection:
        while True:
            data = connection.recv(1024)
            print("Received:", data)
            if not data:
                break
            client_data += data.decode()
            if end_of_stream in client_data:
                break

        client_data_list = client_data.split('\r\n')
        http_request_main_str = client_data_list[0].split(' ')
        request_method = http_request_main_str[0]
        request_code = http_request_main_str[1][-3:]
        host, port = connection.getsockname()

        if request_code.isdigit() and int(request_code) in [status.value for status in HTTPStatus]:
            response_code = request_code
        else:
            response_code = '200'

        body_lines = [
            f"Request Method: {request_method}",
            f"Request Source: ('{host}', {port})",
            f"Response Status: {response_code} {HTTPStatus(int(response_code)).phrase}",
        ]
        for i in client_data_list[2:]:
            if i:
                body_lines.append(i)

        body = "\r\n".join(body_lines) + "\r\n"

        http_headers = (
            f"HTTP/1.1 {response_code} {HTTPStatus(int(response_code)).phrase}\r\n"
            f"Content-Type: text/plain; charset=utf-8\r\n"
            f"Content-Length: {len(body.encode('utf-8'))}\r\n"
            f"Connection: close\r\n"
            f"\r\n"
        )

        connection.sendall(http_headers.encode('utf-8'))
        connection.sendall(body.encode('utf-8'))


with socket.socket() as serverSocket:
    serverSocket.bind((LOCALHOST, 40404))
    serverSocket.listen()

    while True:
        (clientConnection, clientAddress) = serverSocket.accept()
        host, port = serverSocket.getsockname()
        handle_client(clientConnection)
        print(f"Sent data to {clientAddress}")
