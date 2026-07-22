from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLabel, QPushButton, QTableWidget, QTableWidgetItem, 
                             QHeaderView, QLineEdit, QMessageBox)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
import sqlite3

class DashboardWindow(QMainWindow):
    def __init__(self, user_data, on_logout_callback):
        super().__init__()
        self.user = user_data
        self.on_logout_callback = on_logout_callback
        self.db_path = "teacher_tracker.db"
        self.initUI()

    def initUI(self):
        self.setWindowTitle(f"TeacherTracker Pro - [{self.user['role']}] {self.user['username']}")
        self.setGeometry(100, 100, 1000, 650)
        self.setStyleSheet("""
            QMainWindow { background-color: #1e1e2e; }
            QLabel { color: #cdd6f4; font-family: 'Segoe UI', sans-serif; }
            QPushButton { border-radius: 6px; font-weight: bold; padding: 8px; }
        """)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        # Top Bar: Header & Log Out Button
        top_bar = QHBoxLayout()
        header = QLabel(f"🎓 Dashboard | User: {self.user['username']} | Role: {self.user['role']} ({self.user['department']})")
        header.setFont(QFont("Arial", 14, QFont.Bold))
        
        logout_btn = QPushButton("🚪 Log Out")
        logout_btn.setStyleSheet("background-color: #f38ba8; color: #11111b; font-size: 13px;")
        logout_btn.clicked.connect(self.handle_logout)

        top_bar.addWidget(header)
        top_bar.addStretch()
        top_bar.addWidget(logout_btn)
        layout.addLayout(top_bar)

        # Dynamic Controls based on User Role
        if self.user['role'] == "Teacher":
            layout.addLayout(self.create_teacher_controls())
        else:
            layout.addLayout(self.create_student_controls())

        # Main Table Setup
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["ID", "Teacher Name", "Department", "Time Slot", "Status", "Action"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setStyleSheet("""
            QTableWidget { background-color: #313244; color: #cdd6f4; gridline-color: #45475a; }
            QHeaderView::section { background-color: #45475a; color: #cdd6f4; font-weight: bold; }
        """)
        layout.addWidget(self.table)

        self.load_schedules()

    def create_teacher_controls(self):
        layout = QHBoxLayout()
        self.slot_input = QLineEdit()
        self.slot_input.setPlaceholderText("Enter Time Slot (e.g., Sunday 10:00 AM - 11:30 AM)")
        self.slot_input.setStyleSheet("background-color: #313244; color: #cdd6f4; padding: 10px; border: 1px solid #45475a; border-radius: 6px;")
        
        add_btn = QPushButton("➕ Add Schedule Slot")
        add_btn.setStyleSheet("background-color: #a6e3a1; color: #11111b; padding: 10px;")
        add_btn.clicked.connect(self.add_slot)

        layout.addWidget(self.slot_input)
        layout.addWidget(add_btn)
        return layout

    def create_student_controls(self):
        layout = QHBoxLayout()
        refresh_btn = QPushButton("🔄 Refresh Live Schedules")
        refresh_btn.setStyleSheet("background-color: #89b4fa; color: #11111b; padding: 10px;")
        refresh_btn.clicked.connect(self.load_schedules)
        layout.addWidget(refresh_btn)
        return layout

    def handle_logout(self):
        confirm = QMessageBox.question(self, "Logout Confirmation", "Are you sure you want to log out?", 
                                       QMessageBox.Yes | QMessageBox.No)
        if confirm == QMessageBox.Yes:
            self.on_logout_callback()

    def add_slot(self):
        slot_text = self.slot_input.text().strip()
        if not slot_text:
            QMessageBox.warning(self, "Warning", "Please enter time slot details!")
            return

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO schedules (teacher_username, time_slot, is_booked) VALUES (?, ?, 0)", 
                       (self.user['username'], slot_text))
        conn.commit()
        conn.close()

        self.slot_input.clear()
        self.load_schedules()
        QMessageBox.information(self, "Success", "New schedule slot added successfully!")

    def load_schedules(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Load all slots for students, or only teacher's own slots for teacher
        cursor.execute("""
            SELECT s.id, u.username, u.department, s.time_slot, s.is_booked, s.booked_by
            FROM schedules s 
            JOIN users u ON s.teacher_username = u.username
        """)
        records = cursor.fetchall()
        conn.close()

        self.table.setRowCount(0)
        for row_idx, row in enumerate(records):
            slot_id, teacher_name, dept, slot_time, is_booked, booked_by = row

            self.table.insertRow(row_idx)
            self.table.setItem(row_idx, 0, QTableWidgetItem(str(slot_id)))
            self.table.setItem(row_idx, 1, QTableWidgetItem(teacher_name))
            self.table.setItem(row_idx, 2, QTableWidgetItem(dept))
            self.table.setItem(row_idx, 3, QTableWidgetItem(slot_time))

            # Status Column
            status_text = f"BOOKED ({booked_by})" if is_booked else "AVAILABLE"
            self.table.setItem(row_idx, 4, QTableWidgetItem(status_text))

            # Interactive Action Button Inside Table Row
            action_btn = QPushButton()
            
            if self.user['role'] == "Teacher" and teacher_name == self.user['username']:
                action_btn.setText("🗑️ Delete")
                action_btn.setStyleSheet("background-color: #f38ba8; color: #11111b;")
                action_btn.clicked.connect(lambda _, s_id=slot_id: self.delete_slot(s_id))
            elif self.user['role'] == "Student" and not is_booked:
                action_btn.setText("📅 Book Slot")
                action_btn.setStyleSheet("background-color: #89b4fa; color: #11111b;")
                action_btn.clicked.connect(lambda _, s_id=slot_id: self.book_slot(s_id))
            else:
                action_btn.setText("Disabled")
                action_btn.setEnabled(False)

            self.table.setCellWidget(row_idx, 5, action_btn)

    def delete_slot(self, slot_id):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM schedules WHERE id = ?", (slot_id,))
        conn.commit()
        conn.close()
        self.load_schedules()

    def book_slot(self, slot_id):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("UPDATE schedules SET is_booked = 1, booked_by = ? WHERE id = ?", 
                       (self.user['username'], slot_id))
        conn.commit()
        conn.close()
        QMessageBox.information(self, "Success", "Slot booked successfully!")
        self.load_schedules()