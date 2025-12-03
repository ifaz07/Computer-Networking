import socket

server_port = 8085
format = 'utf-8'
buffer_for_message_len = 16

host_name = socket.gethostname()
host_ip = socket.gethostbyname(host_name)
address = (host_ip, server_port)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(address)
server.listen()
print(f"Server is listening...")

while True:
    conn, add = server.accept()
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
                print("Disconnecting from client...", add)
                conn.send("Session Terminated".encode(format))
                print()
            else:
                hours = int(message)
                if hours <= 40:
                    salary = hours * 200
                else:
                    salary = 8000 + (hours - 40) * 300
                response = f"Salary for {hours} hours is Tk {salary}"
                conn.send(response.encode(format))
                print()

    conn.close()
    print(f"Connection closed with {add}") 
