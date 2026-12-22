import socket
import ssl
import threading

#Server information
server_address = ('localhost', 12345)

def receive_data(ssl_socket):
    try:
        while True:
            data = ssl_socket.recv(1024)
            if not data:
                break
            print("Received from server: ", data.decode('utf-8'))
    except:
        pass
    finally:
        print("Disconnected from server")
        ssl_socket.close()

#create client socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#create ssl context
context = ssl.SSLContext(ssl.PROTOCOL_TLS)
context.verify_mode = ssl.CERT_NONE
context.check_hostname = False

#establist ssl connection
ssl_socket = context.wrap_socket(client_socket, server_hostname='localhost')
ssl_socket.connect(server_address)

#thread receive data
receive_thread = threading.Thread(target=receive_data, args=(ssl_socket,))
receive_thread.start()

#send data to server
try:
    while True:
        message = input("Enter your message: ")
        ssl_socket.send(message.encode('utf-8'))
except KeyboardInterrupt:
    pass
finally:
    ssl_socket.close()
