import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QFileDialog
from PyQt5.QtGui import QPixmap, QImage
from PyQt5.QtCore import Qt
import qrcode
from PIL import Image
import io

class QRCodeGenerator(QWidget):
    def __init__(self):
        super().__init__()
        self.qr_img = None
        self.initUI()

    def initUI(self):
        self.setWindowTitle('QR Code Generator')
        self.setGeometry(100, 100, 400, 500)

        layout = QVBoxLayout()

        self.title = QLabel('Enter URL to generate QR Code:')
        layout.addWidget(self.title)

        self.url_input = QLineEdit()
        self.url_input.setPlaceholderText('https://example.com')
        layout.addWidget(self.url_input)

        self.generate_button = QPushButton('Generate QR Code')
        self.generate_button.clicked.connect(self.generate_qr)
        layout.addWidget(self.generate_button)

        self.save_button = QPushButton('Save QR Code')
        self.save_button.clicked.connect(self.save_qr)
        self.save_button.setEnabled(False)  # Initially disabled
        layout.addWidget(self.save_button)

        self.qr_label = QLabel()
        self.qr_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.qr_label)

        self.setLayout(layout)

    def generate_qr(self):
        url = self.url_input.text()
        if not url:
            self.qr_label.setText('Please enter a URL')
            return

        # Generate QR code
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(url)
        qr.make(fit=True)

        img = qr.make_image(fill='black', back_color='white')
        self.qr_img = img

        # Convert PIL image to QPixmap
        buffer = io.BytesIO()
        img.save(buffer, format='PNG')
        buffer.seek(0)
        qimage = QImage.fromData(buffer.read())
        pixmap = QPixmap.fromImage(qimage)

        self.qr_label.setPixmap(pixmap.scaled(200, 200, Qt.KeepAspectRatio))
        self.save_button.setEnabled(True)

    def save_qr(self):
        if self.qr_img is None:
            return
        options = QFileDialog.Options()
        file_path, _ = QFileDialog.getSaveFileName(self, "Save QR Code", "", "PNG Files (*.png);;All Files (*)", options=options)
        if file_path:
            self.qr_img.save(file_path, 'PNG')

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = QRCodeGenerator()
    window.show()
    sys.exit(app.exec_())