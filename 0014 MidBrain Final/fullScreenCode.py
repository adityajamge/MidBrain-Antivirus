from PySide6.QtWidgets import QApplication, QMainWindow, QLabel
import sys

class FullScreenWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # Add a label to see something on screen
        label = QLabel("This is Fullscreen Mode\nPress ESC to exit", self)
        label.setStyleSheet("font-size: 30px; color: white; background-color: black;")
        # label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setCentralWidget(label)

        # Show the window in full screen
        self.showFullScreen()

    def keyPressEvent(self, event):
        # Press ESC to exit fullscreen
        if event.key() == Qt.Key_Escape:
            self.close()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = FullScreenWindow()
    sys.exit(app.exec())
