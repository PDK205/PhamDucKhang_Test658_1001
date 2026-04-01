from PyQt5 import QtCore, QtGui, QtWidgets
import sys
import os

os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = "../../lab-03/platforms"

from cipher.railfence.railfence_cipher import RailFenceCipher


class RailFenceUI(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.cipher = RailFenceCipher()
        self.setupUi()

    def setupUi(self):
        self.setWindowTitle("Rail Fence Cipher")
        self.resize(500, 350)

        self.centralwidget = QtWidgets.QWidget(self)
        self.setCentralWidget(self.centralwidget)

        self.label_title = QtWidgets.QLabel("RAIL FENCE CIPHER", self.centralwidget)
        self.label_title.setGeometry(QtCore.QRect(150, 10, 200, 30))
        self.label_title.setFont(QtGui.QFont("Arial", 14, QtGui.QFont.Bold))
        self.label_title.setAlignment(QtCore.Qt.AlignCenter)

        self.label_plain = QtWidgets.QLabel("Plain Text:", self.centralwidget)
        self.label_plain.setGeometry(QtCore.QRect(20, 60, 100, 30))
        self.txt_plain = QtWidgets.QPlainTextEdit(self.centralwidget)
        self.txt_plain.setGeometry(QtCore.QRect(130, 60, 340, 70))

        self.label_rails = QtWidgets.QLabel("So Rails:", self.centralwidget)
        self.label_rails.setGeometry(QtCore.QRect(20, 145, 100, 30))
        self.spin_rails = QtWidgets.QSpinBox(self.centralwidget)
        self.spin_rails.setGeometry(QtCore.QRect(130, 145, 80, 30))
        self.spin_rails.setMinimum(2)
        self.spin_rails.setValue(3)

        self.label_cipher = QtWidgets.QLabel("Cipher Text:", self.centralwidget)
        self.label_cipher.setGeometry(QtCore.QRect(20, 190, 100, 30))
        self.txt_cipher = QtWidgets.QPlainTextEdit(self.centralwidget)
        self.txt_cipher.setGeometry(QtCore.QRect(130, 190, 340, 70))

        self.btn_encrypt = QtWidgets.QPushButton("Encrypt", self.centralwidget)
        self.btn_encrypt.setGeometry(QtCore.QRect(130, 275, 100, 35))
        self.btn_encrypt.clicked.connect(self.encrypt)

        self.btn_decrypt = QtWidgets.QPushButton("Decrypt", self.centralwidget)
        self.btn_decrypt.setGeometry(QtCore.QRect(260, 275, 100, 35))
        self.btn_decrypt.clicked.connect(self.decrypt)

        self.btn_clear = QtWidgets.QPushButton("Clear", self.centralwidget)
        self.btn_clear.setGeometry(QtCore.QRect(390, 275, 80, 35))
        self.btn_clear.clicked.connect(self.clear)

        self.statusbar = QtWidgets.QStatusBar(self)
        self.setStatusBar(self.statusbar)

    def encrypt(self):
        plain_text = self.txt_plain.toPlainText()
        num_rails = self.spin_rails.value()
        if not plain_text:
            self.statusbar.showMessage("Vui long nhap Plain Text!")
            return
        result = self.cipher.rail_fence_encrypt(plain_text, num_rails)
        self.txt_cipher.setPlainText(result)
        self.statusbar.showMessage("Ma hoa thanh cong!")

    def decrypt(self):
        cipher_text = self.txt_cipher.toPlainText()
        num_rails = self.spin_rails.value()
        if not cipher_text:
            self.statusbar.showMessage("Vui long nhap Cipher Text!")
            return
        result = self.cipher.rail_fence_decrypt(cipher_text, num_rails)
        self.txt_plain.setPlainText(result)
        self.statusbar.showMessage("Giai ma thanh cong!")

    def clear(self):
        self.txt_plain.clear()
        self.txt_cipher.clear()
        self.statusbar.showMessage("Da xoa!")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = RailFenceUI()
    window.show()
    sys.exit(app.exec_())
