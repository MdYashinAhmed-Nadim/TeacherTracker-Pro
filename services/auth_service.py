import sqlite3
import hashlib

class AuthService:
    def __init__(self, db_path="teacher_tracker.db"):
        self.db_path = db_path
        self._init_db()

    def _get_connection(self):
        return sqlite3.connect(self.db_path)

    def _init_db(self):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            
            # Users Table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    password_hash TEXT NOT NULL,
                    role TEXT NOT NULL,
                    department TEXT
                )
            """)
            
            # Schedules Table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS schedules (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    teacher_username TEXT NOT NULL,
                    time_slot TEXT NOT NULL,
                    booked_by TEXT DEFAULT NULL,
                    is_booked INTEGER DEFAULT 0
                )
            """)
            
            # Auto Migration: booked_by কলাম না থাকলে যুক্ত করবে
            cursor.execute("PRAGMA table_info(schedules)")
            columns = [column[1] for column in cursor.fetchall()]
            if 'booked_by' not in columns:
                cursor.execute("ALTER TABLE schedules ADD COLUMN booked_by TEXT DEFAULT NULL")

            conn.commit()

    def _hash_password(self, password: str) -> str:
        return hashlib.sha256(password.encode('utf-8')).hexdigest()

    def register_user(self, username, email, password, role, department="CSE"):
        hashed_pw = self._hash_password(password)
        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO users (username, email, password_hash, role, department)
                    VALUES (?, ?, ?, ?, ?)
                """, (username, email, hashed_pw, role, department))
                conn.commit()
                return True, "রেজিস্ট্রেশন সফল হয়েছে!"
        except sqlite3.IntegrityError:
            return False, "এই ইউজারনেম বা ইমেইল দিয়ে আগেই অ্যাকাউন্ট খোলা হয়েছে!"

    def login_user(self, username_or_email, password):
        hashed_pw = self._hash_password(password)
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT username, email, role, department FROM users
                WHERE (username = ? OR email = ?) AND password_hash = ?
            """, (username_or_email, username_or_email, hashed_pw))
            user = cursor.fetchone()
            
            if user:
                return True, {
                    "username": user[0],
                    "email": user[1],
                    "role": user[2],
                    "department": user[3]
                }
            return False, "ভুল ইউজারনেম বা পাসওয়ার্ড!"