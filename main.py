import sys
from PyQt5.QtWidgets import QApplication
from views.login_view import LoginWindow
from views.dashboard_view import DashboardWindow

class AppController:
    def __init__(self):
        self.show_login()

    def show_login(self):
        self.login_window = LoginWindow(self.show_dashboard)
        self.login_window.show()

    def show_dashboard(self, user_data):
        self.dashboard = DashboardWindow(user_data, self.handle_logout)
        self.dashboard.show()
        self.login_window.close()

    def handle_logout(self):
        self.dashboard.close()
        self.show_login()

def main():
    app = QApplication(sys.argv)
    controller = AppController()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()