import base64
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.base64.base64 import Ui_MainWindow

class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.encryptBtn.clicked.connect(self.encrypt_message)
        self.ui.decryptBtn.clicked.connect(self.decrypt_message)

    def encrypt_message(self):
        message = self.ui.plainTextEdit.toPlainText()
        decoded_bytes = base64.b64encode(message.encode('utf-8'))
        decoded_string = decoded_bytes.decode('utf-8')
        
        with open("data.txt", "w") as file:
            file.write(decoded_string)

        msg = QMessageBox()
        msg.setIcon(QMessageBox.Information)
        msg.setText("Message has been encrypted and saved successfully!")
        msg.exec_()

    def decrypt_message(self):
        message = self.ui.plainTextEdit.toPlainText()
        decoded_bytes = base64.b64decode(message.encode('utf-8'))
        decoded_string = decoded_bytes.decode('utf-8')

        with open("data.txt", "w") as file:
            file.write(decoded_string)

        msg = QMessageBox()
        msg.setIcon(QMessageBox.Information)
        msg.setText("Message has been decrypted and saved successfully!")
        msg.exec_()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
    