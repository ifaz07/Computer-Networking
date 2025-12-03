import socket

server_port = 8080 #server port number lagbe
format = 'utf-8' #encoding format
buffer_for_message_len = 16 #buffer size for message length in bytes

#create a server address
host_name = socket.gethostname() #get the host name
host_ip = socket.gethostbyname(host_name) #get the host IP address

address = (host_ip, server_port) #create a tuple for address (server socket add)

#creating the socket for client #no binding is needed for client socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #create a TCP socket

#connect to the server
client.connect(address) #connect to the server using the address

def message_to_send(message): #Hi 1character 1 byte(space dileo)
    message = message.encode(format) #encode the message to bytes
    message_length = len(message) #get the length of the message
    message_length = str(message_length).encode(format) #convert length to bytes
    padding = b' ' * (buffer_for_message_len - len(message_length)) #pad the length to fit the buffer size
    #b' ' 2 byte space, buffer size 16 byte, length 2 byte, remaining 14 byte space lagbe
    ##### b represents str is already in bytes tai space o bytes a convert kore nbo
    message_length += padding #add padding to the length (2+15 spaces) 2 is str which is 1 byte)
    client.send(message_length) #send the length of the message to the server
    client.send(message) #send the actual message to the server

    print(client.recv(2048).decode(format)) #receive a response from the server (not used here, but can be implemented)
    

message_to_send(f"Hostname: {host_name} and IP: {host_ip}") #example message to send to the server
message_to_send("Disconnect") 

# taling user input bar bar nibo
# while True:
#     message = input("Enter your message (type 'Disconnect' to exit): ") #take user input
#     message_to_send(message)
#     if message == "Disconnect": #if the user types "Disconnect", send it and break the loop
#         break
