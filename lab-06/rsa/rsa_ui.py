from PyQt5 import QtCore, QtGui, QtWidgets
import sys, os

os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = "../../lab-03/platforms"

from cipher.rsa.rsa_cipher import RSACipher


class RSAUi(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.cipher = RSACipher()
        self.keys = None
        self.setupUi()

    def setupUi(self):
        self.setWindowTitle("RSA Cipher")
        self.resize(800, 400)

        self.centralwidget = QtWidgets.QWidget(self)
        self.setCentralWidget(self.centralwidget)

        self.label_title = QtWidgets.QLabel("RSA CIPHER", self.centralwidget)
        self.label_title.setGeometry(QtCore.QRect(300, 10, 200, 30))
        self.label_title.setFont(QtGui.QFont("Arial", 14, QtGui.QFont.Bold))
        self.label_title.setAlignment(QtCore.Qt.AlignCenter)

        self.btn_generate_keys = QtWidgets.QPushButton("Generate Keys", self.centralwidget)
        self.btn_generate_keys.setGeometry(QtCore.QRect(570, 10, 120, 30))
        self.btn_generate_keys.clicked.connect(self.generate_keys)

        # Plain text
        self.label_plain = QtWidgets.QLabel("Plain Text:", self.centralwidget)
        self.label_plain.setGeometry(QtCore.QRect(20, 70, 100, 30))
        self.txt_plain = QtWidgets.QPlainTextEdit(self.centralwidget)
        self.txt_plain.setGeometry(QtCore.QRect(130, 70, 250, 80))

        # Cipher text
        self.label_cipher = QtWidgets.QLabel("Cipher Text:", self.centralwidget)
        self.label_cipher.setGeometry(QtCore.QRect(20, 170, 100, 30))
        self.txt_cipher = QtWidgets.QPlainTextEdit(self.centralwidget)
        self.txt_cipher.setGeometry(QtCore.QRect(130, 170, 250, 80))

        # Encrypt / Decrypt buttons
        self.btn_encrypt = QtWidgets.QPushButton("Encrypt", self.centralwidget)
        self.btn_encrypt.setGeometry(QtCore.QRect(130, 265, 100, 35))
        self.btn_encrypt.clicked.connect(self.encrypt)

        self.btn_decrypt = QtWidgets.QPushButton("Decrypt", self.centralwidget)
        self.btn_decrypt.setGeometry(QtCore.QRect(280, 265, 100, 35))
        self.btn_decrypt.clicked.connect(self.decrypt)

        # Information
        self.label_info = QtWidgets.QLabel("Information:", self.centralwidget)
        self.label_info.setGeometry(QtCore.QRect(420, 70, 100, 30))
        self.txt_info = QtWidgets.QPlainTextEdit(self.centralwidget)
        self.txt_info.setGeometry(QtCore.QRect(530, 70, 240, 80))
        self.txt_info.setReadOnly(True)

        # Signature
        self.label_sig = QtWidgets.QLabel("Signature:", self.centralwidget)
        self.label_sig.setGeometry(QtCore.QRect(420, 170, 100, 30))
        self.txt_sig = QtWidgets.QPlainTextEdit(self.centralwidget)
        self.txt_sig.setGeometry(QtCore.QRect(530, 170, 240, 80))
        self.txt_sig.setReadOnly(True)

        # Sign / Verify buttons
        self.btn_sign = QtWidgets.QPushButton("Sign", self.centralwidget)
        self.btn_sign.setGeometry(QtCore.QRect(530, 265, 100, 35))
        self.btn_sign.clicked.connect(self.sign)

        self.btn_verify = QtWidgets.QPushButton("Verify", self.centralwidget)
        self.btn_verify.setGeometry(QtCore.QRect(660, 265, 100, 35))
        self.btn_verify.clicked.connect(self.verify)

        self.statusbar = QtWidgets.QStatusBar(self)
        self.setStatusBar(self.statusbar)

    def generate_keys(self):
        self.statusbar.showMessage("Dang tao khoa...")
        QtWidgets.QApplication.processEvents()
        self.cipher.generate_keys()
        self.keys = self.cipher.load_keys()
        self.txt_info.setPlainText("Keys generated!\nPublic & Private key saved.")
        self.statusbar.showMessage("Tao khoa thanh cong!")

    def encrypt(self):
        if not self.keys:
            self.statusbar.showMessage("Vui long Generate Keys truoc!")
            return
        plain = self.txt_plain.toPlainText()
        if not plain:
            self.statusbar.showMessage("Nhap Plain Text!")
            return
        try:
            result = self.cipher.encrypt(plain, self.keys['public_key'])
            self.txt_cipher.setPlainText(result.hex())
            self.statusbar.showMessage("Ma hoa thanh cong!")
        except Exception as e:
            self.statusbar.showMessage(f"Loi: {str(e)}")

    def decrypt(self):
        if not self.keys:
            self.statusbar.showMessage("Vui long Generate Keys truoc!")
            return
        cipher_hex = self.txt_cipher.toPlainText()
        if not cipher_hex:
            self.statusbar.showMessage("Nhap Cipher Text!")
            return
        try:
            result = self.cipher.decrypt(bytes.fromhex(cipher_hex), self.keys['private_key'])
            self.txt_plain.setPlainText(result)
            self.statusbar.showMessage("Giai ma thanh cong!")
        except Exception as e:
            self.statusbar.showMessage(f"Loi: {str(e)}")

    def sign(self):
        if not self.keys:
            self.statusbar.showMessage("Vui long Generate Keys truoc!")
            return
        message = self.txt_plain.toPlainText()
        if not message:
            self.statusbar.showMessage("Nhap Plain Text de ky!")
            return
        try:
            sig = self.cipher.sign(message, self.keys['private_key'])
            self.txt_sig.setPlainText(sig.hex())
            self.statusbar.showMessage("Ky thanh cong!")
        except Exception as e:
            self.statusbar.showMessage(f"Loi: {str(e)}")

    def verify(self):
        if not self.keys:
            self.statusbar.showMessage("Vui long Generate Keys truoc!")
            return
        message = self.txt_plain.toPlainText()
        sig_hex = self.txt_sig.toPlainText()
        if not message or not sig_hex:
            self.statusbar.showMessage("Nhap Plain Text va Signature!")
            return
        try:
            result = self.cipher.verify(message, bytes.fromhex(sig_hex), self.keys['public_key'])
            self.statusbar.showMessage("Chu ky hop le!" if result else "Chu ky khong hop le!")
        except Exception as e:
            self.statusbar.showMessage(f"Loi: {str(e)}")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = RSAUi()
    window.show()
    sys.exit(app.exec_())
