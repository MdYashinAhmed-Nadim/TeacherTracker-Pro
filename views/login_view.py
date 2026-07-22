from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox, QComboBox, QStackedWidget)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from services.auth_service import AuthService

class LoginWindow(QWidget):
    def __init__(self, on_login_success):
        super().__init__()
        self.auth_service = AuthService()
        self.on_login_success = on_login_success
        self.initUI()

    def initUI(self):
        self.setWindowTitle("TeacherTracker Pro - Login & Signup")
        self.setFixedSize(450, 550)
        self.setStyleSheet("""
            QWidget { background-color: #1e1e2e; color: #cdd6f4; font-family: 'Segoe UI', sans-serif; }
            QLineEdit { background-color: #313244; border: 1px solid #45475a; border-radius: 8px; padding: 10px; color: #cdd6f4; }
            QPushButton { background-color: #89b4fa; color: #11111b; font-weight: bold; border-radius: 8px; padding: 12px; }
            QPushButton:hover { background-color: #b4befe; }
            QComboBox { background-color: #313244; border: 1px solid #45475a; border-radius: 8px; padding: 8px; color: #cdd6f4; }
        """)

        self.layout = QVBoxLayout(self)
        self.stacked_widget = QStackedWidget()
        self.stacked_widget.addWidget(self.create_login_widget())
        self.stacked_widget.addWidget(self.create_signup_widget())
        self.layout.addWidget(self.stacked_widget)

    def create_login_widget(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)

        title = QLabel("🔐 Welcome Back")
        title.setFont(QFont("Arial", 18, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        self.login_user_input = QLineEdit()
        self.login_user_input.setPlaceholderText("Username or Email")
        layout.addWidget(self.login_user_input)

        self.login_pass_input = QLineEdit()
        self.login_pass_input.setPlaceholderText("Password")
        self.login_pass_input.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.login_pass_input)

        login_btn = QPushButton("Login")
        login_btn.clicked.connect(self.handle_login)
        layout.addWidget(login_btn)

        toggle_btn = QPushButton("Don't have an account? Sign Up")
        toggle_btn.setStyleSheet("background: transparent; color: #89b4fa;")
        toggle_btn.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(1))
        layout.addWidget(toggle_btn)

        return widget

    def create_signup_widget(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)

        title = QLabel("📝 Create Account")
        title.setFont(QFont("Arial", 18, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        self.reg_user_input = QLineEdit()
        self.reg_user_input.setPlaceholderText("Username")
        layout.addWidget(self.reg_user_input)

        self.reg_email_input = QLineEdit()
        self.reg_email_input.setPlaceholderText("Gmail / Email")
        layout.addWidget(self.reg_email_input)

        self.reg_pass_input = QLineEdit()
        self.reg_pass_input.setPlaceholderText("Password")
        self.reg_pass_input.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.reg_pass_input)

        self.role_combo = QComboBox()
        self.role_combo.addItems(["Student", "Teacher"])
        layout.addWidget(self.role_combo)

        self.dept_input = QLineEdit()
        self.dept_input.setPlaceholderText("Department (e.g. CSE, SWE)")
        layout.addWidget(self.dept_input)

        signup_btn = QPushButton("Sign Up")
        signup_btn.clicked.connect(self.handle_signup)
        layout.addWidget(signup_btn)

        toggle_btn = QPushButton("Already have an account? Login")
        toggle_btn.setStyleSheet("background: transparent; color: #89b4fa;")
        toggle_btn.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(0))
        layout.addWidget(toggle_btn)

        return widget

    def handle_login(self):
        user = self.login_user_input.text()
        pw = self.login_pass_input.text()
        success, result = self.auth_service.login_user(user, pw)
        if success:
            self.on_login_success(result)
        else:
            QMessageBox.critical(self, "Error", result)

    def handle_signup(self):
        username = self.reg_user_input.text()
        email = self.reg_email_input.text()
        pw = self.reg_pass_input.text()
        role = self.role_combo.currentText()
        dept = self.dept_input.text() or "CSE"

        if not username or not email or not pw:
            QMessageBox.warning(self, "Warning", "সবঘর পূরণ করুন!")
            return

        success, msg = self.auth_service.register_user(username, email, pw, role, dept)
        if success:
            QMessageBox.information(self, "Success", msg)
            self.stacked_widget.setCurrentIndex(0)
        else:
            QMessageBox.critical(self, "Error", msg)