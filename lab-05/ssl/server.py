import socket
import ssl
import threading

#Server information
server_address = ('localhost', 12345)

#Connected clients list
clients = []

def handle_client(client_socket):
    try:
        while True:
            data = client_socket.recv(1024)
            if not data:
                break
            print("Received from client: ", data.decode('utf-8'))

            # Broadcast received message to all clients
            for client in clients:
                if client != client_socket:
                    try:
                        client.send(data)
                    except:
                        client.remove(client)
    except:
        clients.remove(client_socket)
    finally:
        print("Disconnected from client: ", client_socket.getpeername())
        clients.remove(client_socket)
        client_socket.close()

#Create server socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(server_address)
server_socket.listen(5)

print("Server is waitting for connections...")

while True:
    #Accept a new connection
    client_socket, client_address = server_socket.accept()

    #Create SSL context
    context = ssl.SSLContext(ssl.PROTOCOL_TLS)
    context.load_cert_chain(certfile="./certificates/server-cert.crt",
    keyfile="./certificates/server-key.key")

    #establist ssl connection
    ssl_socket = context.wrap_socket(client_socket, server_side=True)

    #thread client handling
    client_thread = threading.Thread(target=handle_client, args=(ssl_socket,))
    client_thread.start()


