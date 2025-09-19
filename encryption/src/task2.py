
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout
alphabet_tuple = (
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w',
    'x', 'y', 'z'
)
def caesar_encrypt(plain_text, shift):
    e_text=""
    for char in plain_text:
        i = (alphabet_tuple.index(char)+shift)%26
        e_text+=alphabet_tuple[i]
    return e_text
class StringInputApp(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        # Create widgets
        self.text_input = QLineEdit()
        self.text_input.setPlaceholderText("Enter a string...")  # Optional hint text

        self.button = QPushButton('Submit')
        self.result_label = QLabel('')  # Will show output

        # Set up layout
        layout = QVBoxLayout()
        layout.addWidget(self.text_input)       # Input field at the top
        layout.addWidget(self.button)
        layout.addWidget(self.result_label)

        self.setLayout(layout)

        # Connect button click to function
        self.button.clicked.connect(self.handle_input)

        # Window settings
        self.setWindowTitle('String Input Example')
        self.resize(300, 300)  # Set size

        # Center the window
        frame_geometry = self.frameGeometry()
        screen_center = QApplication.primaryScreen().availableGeometry().center()
        frame_geometry.moveCenter(screen_center)
        self.move(frame_geometry.topLeft())

        self.show()

    def handle_input(self):
        user_input = self.text_input.text()
        all_shifts = ""
        print("e")
        file= open("dictionary.txt")
        words =[line.strip().lower() for line in file]
        for i in range(25):
            txt = caesar_encrypt(user_input, i + 1)
            if txt in words:
                all_shifts += f"Shift {i + 1}: {txt}\n"
        print("here")
        self.result_label.setText(all_shifts)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = StringInputApp()
    sys.exit(app.exec_())
