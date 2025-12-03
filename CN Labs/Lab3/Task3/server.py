import socket
import threading

server_port = 8080
format = 'utf-8'
buffer_for_message_len = 16

host_name = socket.gethostname()
host_ip = socket.gethostbyname(host_name)

address = (host_ip, server_port)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(address)

server.listen()
print(f"Server is listening...")

def serve_a_client(conn, add):
    print(f"Connection established with {add}")
    connected = True
    
    while connected:
        message_length = conn.recv(buffer_for_message_len).decode(format)
        print(f"Received message length: {message_length}")

        if message_length:
            message_length = int(message_length)
            message = conn.recv(message_length).decode(format)
          
            if message == "Disconnect":
                connected = False
                print("Disconnecting from client...",add)
                conn.send("Session Terminated".encode(format))
                print()
            else:
                print(message)
                vowels = "aeiouAEIOU"
                counter = 0
                for char in message:
                    if char in vowels:
                        counter += 1
                print(f"Vowel found: {counter}")
                if counter == 0:
                    response = f"Not enough vowels in the message"
                    conn.send(response.encode(format))
                elif counter <= 2:
                    response = f"Enough vowels I guess"
                    conn.send(response.encode(format))
                else:
                    response = f"Too many vowels"
                    conn.send(response.encode(format))
                print()

    conn.close()
    print(f"Connection closed with {add}")

while True:
    conn, add = server.accept()
    thread = threading.Thread(target=serve_a_client, args=(conn, add))
    thread.start()
    print(f"Active connections: {threading.activeCount() - 1}")
    print() 