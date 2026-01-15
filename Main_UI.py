from typing import Self
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QTextEdit, QLineEdit, QPushButton, QLabel, QScrollArea,
    QSizePolicy, QInputDialog, QMessageBox, QComboBox
)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt, QCoreApplication,QTimer
from PyQt5.QtWidgets import QLabel
import sys, threading, time

from chatbot_sv import  name, play_bau_cua, play_tai_xiu,os,responses,get_response,save_history
import google.generativeai as genai
class ChatBubble(QLabel):
    def __init__(self, text, sender="bot"):
        super().__init__(text)
        self.setFont(QFont("Arial", 12))
        self.setWordWrap(True)
        self.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Fixed)
        color = "#DCF8C6" if sender == "bot" else "#ABEBC6"
        self.setStyleSheet(f"background-color: {color}; border-radius: 10px; padding: 8px;")

class ChatBotMessenger(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ChatBotSV - Khong VIP Pro lam")
        self.setGeometry(200, 100, 500, 600)
        self.layout = QVBoxLayout()
        self.chat_area = QVBoxLayout()
        self.chat_area.setAlignment(Qt.AlignTop)

        self.use_gemini_mode = False
        genai.configure(api_key="AIzaSyDHWuLF-xTv4kegusmXof8NlsUXHUgDcRg")
        self.model = genai.GenerativeModel("gemini-2.5-flash-preview-04-17")

        scroll_widget = QWidget()
        scroll_widget.setLayout(self.chat_area)

        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setWidget(scroll_widget)
        self.scroll_area.setStyleSheet("background-color: #f5f5f5;")

        self.input_line = QLineEdit()
        self.input_line.setPlaceholderText("Nhập tin nhắn...")
        self.input_line.setFont(QFont("Arial", 12))
        self.input_line.returnPressed.connect(self.send_message)

        self.send_button = QPushButton("Gửi")
        self.send_button.setFont(QFont("Arial", 12))
        self.send_button.clicked.connect(self.send_message)

        self.bau_cua_button = QPushButton("🎮 Bầu Cua")
        self.bau_cua_button.clicked.connect(self.play_bau_cua_ui)
        self.balance = 1000

        self.tai_xiu_button = QPushButton("🎲 Tài Xỉu")
        self.tai_xiu_button.clicked.connect(self.play_tai_xiu_ui)

        input_layout = QHBoxLayout()
        input_layout.addWidget(self.input_line)
        input_layout.addWidget(self.send_button)

        button_layout = QHBoxLayout()
        button_layout.addWidget(self.bau_cua_button)
        button_layout.addWidget(self.tai_xiu_button)

        self.layout.addWidget(self.scroll_area)
        self.layout.addLayout(input_layout)
        self.layout.addLayout(button_layout)
        self.setLayout(self.layout)

        self.rename_button = QPushButton("📝 Đổi tên")
        self.rename_button.clicked.connect(self.rename_user)
        button_layout.addWidget(self.rename_button)
        self.user_name = self.ask_user_name()
        self.add_chat_bubble(f"Chào {self.user_name} cute ơi! Gõ gì đó nè 🐾", "bot")

    def add_chat_bubble(self, text, sender):
        bubble = ChatBubble(text, sender)
        wrapper = QHBoxLayout()
        if sender == "bot":
            wrapper.addWidget(bubble)
            wrapper.addStretch()
        else:
            wrapper.addStretch()
            wrapper.addWidget(bubble)
        self.chat_area.addLayout(wrapper)
        QCoreApplication.processEvents()
        self.scroll_area.verticalScrollBar().setValue(self.scroll_area.verticalScrollBar().maximum())

    def send_message(self):
     user_text = self.input_line.text().strip()
     if not user_text:
        return
     self.add_chat_bubble(user_text, "user")
     self.input_line.clear()

     self.get_bot_response(user_text)
 
    def get_bot_response(self, user_input):
      if self.use_gemini_mode:
        try:
            response = self.model.generate_content(user_input)
            reply = response.text
        except Exception as e:
            reply = f"⚠️ Lỗi khi dùng Gemini API: {e}"
        self.add_chat_bubble(reply, "bot")
        save_history(user_input, reply)
        return
      response = get_response(user_input, self.user_name)
      save_history(user_input, response)
      special_response = f" Thôi {self.user_name} ơi, đưa ba thằng đần -999k- đi, mình hết ý tưởng rùi, hí hí! 🥳 (Hỏi linh tinh tốn tài nguyên á!) "

      if response.strip() == special_response.strip():
         self.add_chat_bubble(response, "bot")
         try_something = QMessageBox.question(
            self,
            "Chết não rồi,huhuhu!!",
            f"{self.user_name} ơi, bạn muốn thử sức mạnh tuyệt đối không?",
            QMessageBox.Yes | QMessageBox.No
        )
         if try_something == QMessageBox.Yes:
            self.add_chat_bubble(f"{self.user_name} cute ơi, đã mở cho bạn rùi! Khám phá đi nha! 😎 (Nhưng đừng lạm dụng, tốn tiền nhà làm á!)", "bot")
            genai.configure(api_key="AIzaSyDHWuLF-xTv4kegusmXof8NlsUXHUgDcRg")
            self.use_gemini_mode = True
         else:
            self.add_chat_bubble(f"Ok {self.user_name} ơi, tiếp tục chơi với mình nha! Có gì hỏi tiếp nha! 🐾 (Hỏi ít thôi, đừng làm mình cháy máy nha!)", "bot")
            self.use_gemini_mode = False
      else:
        self.add_chat_bubble(response, "bot")
        self.use_gemini_mode = False


    def play_bau_cua_ui(self):
        bau_cua_list = ['Bầu', 'Cua', 'Tôm', 'Cá', 'Gà', 'Nai']
        bet_animal, ok1 = QInputDialog.getItem(self, "Bầu Cua", "Chọn con vật muốn cược:", bau_cua_list, 0, False)
        if not ok1:
            return
        
        bet_amount_str, ok2 = QInputDialog.getText(self, "Bầu Cua", "Nhập số xu muốn cược:")
        if not ok2 or not bet_amount_str.isdigit():
            self.add_chat_bubble("⚠️ Vui lòng nhập số hợp lệ.", "bot")
            return
        
        bet_amount = int(bet_amount_str)
        if bet_amount <= 0 or bet_amount > self.balance:
            self.add_chat_bubble("⚠️ Số tiền cược không hợp lệ.", "bot")
            return
        if self.balance==0:
            self.add_chat_bubble("⚠️ Bạn đã hết tiền ", "bot")

        response, self.balance = play_bau_cua(bet_animal, bet_amount, self.balance)
        self.add_chat_bubble(f"🎮 Đặt cược: {bet_animal} ({bet_amount} xu)", "user")
        self.add_chat_bubble(response, "bot")
        save_history(f"Bầu cua - Cược: {bet_animal} ({bet_amount} xu)", response, content_type="game")

    def play_tai_xiu_ui(self):
     choice, ok = QInputDialog.getItem(self, "Tài Xỉu", "Chọn Tài hay Xỉu:", ["Tài", "Xỉu"], 0, False)
     if not ok:
         return
     bet_amount_str, ok2 = QInputDialog.getText(self, "Tài Xỉu", "Nhập số xu muốn cược:")
     if not ok2 or not bet_amount_str.isdigit():
         self.add_chat_bubble("⚠️ Vui lòng nhập số hợp lệ.", "bot")
         return

     bet_amount = int(bet_amount_str)
     if bet_amount <= 0 or bet_amount > self.balance:
         self.add_chat_bubble("⚠️ Số tiền cược không hợp lệ.", "bot")
         return

     self.add_chat_bubble(f"🎲 Đặt cược: {choice} ({bet_amount} xu)", "user")
     response ,  self.balance = play_tai_xiu(self.user_name, choice, bet_amount, self.balance)
     self.add_chat_bubble(response, "bot")
     save_history(f"Tài Xỉu - Chọn: {choice}", response, content_type="game")

    def rename_user(self):
     new_name, ok = QInputDialog.getText(self, "Đổi tên", "Nhập tên mới của bạn:")
     if ok and new_name.strip():
        with open("C:\\3 thng dan\\name.txt", "w", encoding="utf-8") as f:
            f.write(new_name.strip())
        self.user_name = new_name.strip()
        self.add_chat_bubble(f" Đã đổi tên thành {self.user_name} nha!", "bot")
    
    def ask_user_name(self):
        file_path = "C:\\3 thng dan\\name.txt"
        if os.path.exists(file_path):
            with open(file_path, "r", encoding="utf-8") as f:
                name = f.read().strip()
                if name:
                    return name        
        name_input, ok = QInputDialog.getText(self, "Nhập tên", "Nhập tên của bạn:")
        if ok and name_input.strip():
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(name_input.strip())
            return name_input.strip()
        return "Bạn"

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = ChatBotMessenger()
    window.show()
    sys.exit(app.exec_())
