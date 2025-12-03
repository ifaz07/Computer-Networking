import socket

server_port = 8080 #server port number lagbe
format = 'utf-8' #encoding format
buffer_for_message_len = 16 #buffer size for message length in bytes

#create a server address
host_name = socket.gethostname() #get the host name
host_ip = socket.gethostbyname(host_name) #get the host IP address

address = (host_ip, server_port) #create a tuple for address (server socket add)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #create a TCP socket
server.bind(address) #bind the server socket to the address

server.listen() #listen for incoming connections, with a backlog 
print(f"Server is listening...") #print the server address
while True: #wait for a client to connect
    conn, add = server.accept() #accept a connection from a client, it returns (object, address)
    print(f"Connection established with {add}") #print the address of the connected client
    connected = True #flag to check if the client is connected
    
    while connected:
        message_length = conn.recv(buffer_for_message_len).decode(format) #receive the length of the message from the client
        print(f"Received message length: {message_length}") #print the received message length

        if message_length: #checks if message_length is not empty
            message_length = int(message_length) #convert the message length to an integer
            message = conn.recv(message_length).decode(format) #receive the actual message from the client
           #message er size joddur oddur buffer allocate krbo message length hocche original
          
            if message == "Disconnect": #if the message is "Disconnect", close the connection
                connected = False #set connected to False to exit the loop  
                print("Disconnecting from client...",add) #print a disconnect message
                conn.send("Session Terminated".encode(format)) #send a disconnect acknowledgment to the client
                print()
            else:
                print(message) #print the received message
                #send a response back to the client
                response = f"Message received successfully!"
                conn.send(response.encode(format))
                print()

    conn.close() #close the connection after the client disconnects
    print(f"Connection closed with {add}") #print a message indicating the connection is closed
