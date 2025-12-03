import socket

server_port = 8080
format = 'utf-8'
buffer_for_message_len = 16

host_name = socket.gethostname()
host_ip = socket.gethostbyname(host_name)

address = (host_ip, server_port)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(address)

def message_to_send(message):
    message = message.encode(format)
    message_length = len(message)
    message_length = str(message_length).encode(format)
    padding = b' ' * (buffer_for_message_len - len(message_length))
    message_length += padding
    client.send(message_length)
    client.send(message)
    print(client.recv(2048).decode(format))
    

while True:
    message = input("Enter your message (type 'Disconnect' to exit): ")
    message_to_send(message)
    if message == "Disconnect":
        break
