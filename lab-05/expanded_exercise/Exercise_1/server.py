import base64
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.ssl.server import Ui_MainWindow
import socket
import ssl
import threading


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Server information
        self.server_address = ('localhost', 12345)

        # Connected clients list
        self.clients = []

        # Chạy server trên luồng riêng để không bị treo giao diện UI
        threading.Thread(target=self.start_server, daemon=True).start()

    def handle_client(self, client_socket):
        try:
            while True:
                data = client_socket.recv(1024)
                if not data:
                    break
                self.ui.plainTextEdit.appendPlainText(f"Received from client: {data.decode('utf-8')}")

                # Broadcast received message to all clients
                for client in self.clients:
                    if client != client_socket:
                        try:
                            client.send(data)
                        except:
                            self.clients.remove(client)
        except:
            self.clients.remove(client_socket)
        finally:
            self.ui.plainTextEdit.appendPlainText(f"Disconnected from client: {client_socket.getpeername()}")
            self.clients.remove(client_socket)
            client_socket.close()

    def start_server(self):
        # Create server socket
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.bind(self.server_address)
        server_socket.listen(5)

        print("Server is waitting for connections...")

        while True:
            # Accept a new connection
            client_socket, client_address = server_socket.accept()

            # Create SSL context
            context = ssl.SSLContext(ssl.PROTOCOL_TLS)
            context.load_cert_chain(
                certfile="./certificates/server-cert.crt",
                keyfile="./certificates/server-key.key"
            )

            # establist ssl connection
            ssl_socket = context.wrap_socket(client_socket, server_side=True)

            # thread client handling
            client_thread = threading.Thread(target=self.handle_client, args=(ssl_socket,))
            client_thread.start()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
