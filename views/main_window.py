from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLabel, QPushButton, QTableWidget, QTableWidgetItem, 
                             QHeaderView, QMessageBox)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from services.firebase_service import FirebaseService
from services.slot_engine import SlotEngine

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.fb_service = FirebaseService()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("TeacherTracker Pro v1.0")
        self.setGeometry(100, 100, 900, 600)
        
        # Professional Styling (Dark Theme)
        self.setStyleSheet("""
            QMainWindow { background-color: #1e1e2e; }
            QLabel { color: #cdd6f4; font-size: 16px; font-weight: bold; }
            QPushButton { 
                background-color: #89b4fa; color: #11111b; 
                border-radius: 8px; padding: 10px; font-weight: bold; 
            }
            QPushButton:hover { background-color: #b4befe; }
            QTableWidget { 
                background-color: #313244; color: #cdd6f4; 
                gridline-color: #45475a; border-radius: 8px; 
            }
            QHeaderView::section { 
                background-color: #45475a; color: #cdd6f4; 
                font-weight: bold; border: none; 
            }
        """)

        # Main Layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        # Header
        header = QLabel("🎓 Teacher Tracker & Slot Analytics")
        header.setFont(QFont("Arial", 18, QFont.Bold))
        header.setAlignment(Qt.AlignCenter)
        layout.addWidget(header)

        # Action Buttons
        btn_layout = QHBoxLayout()
        self.refresh_btn = QPushButton("🔄 Sync & Load Schedule")
        self.refresh_btn.clicked.connect(self.load_data)
        btn_layout.addWidget(self.refresh_btn)
        layout.addLayout(btn_layout)

        # Table Layout
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Teacher Name", "Department", "Free Slots", "Status"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        layout.addWidget(self.table)

    def load_data(self):
        schedules = self.fb_service.get_teachers_schedule()
        self.table.setRowCount(0)

        if not schedules:
            QMessageBox.warning(self, "Notice", "No live data found or Firebase not configured!")
            return

        for row, teacher in enumerate(schedules):
            self.table.insertRow(row)
            self.table.setItem(row, 0, QTableWidgetItem(teacher.get('teacher_name', 'N/A')))
            self.table.setItem(row, 1, QTableWidgetItem(teacher.get('department', 'N/A')))
            
            free_slots = SlotEngine.calculate_free_slots(teacher.get('slots', []))
            slots_str = ", ".join(free_slots) if free_slots else "No Free Slots"
            
            status = "AVAILABLE" if free_slots else "BUSY"
            
            self.table.setItem(row, 2, QTableWidgetItem(slots_str))
            self.table.setItem(row, 3, QTableWidgetItem(status))