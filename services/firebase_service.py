import os
import firebase_admin
from firebase_admin import credentials, firestore

class FirebaseService:
    """Enterprise-grade Singleton Service for Firebase Operations with Fallback Mock Data."""
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(FirebaseService, cls).__new__(cls)
            cls._instance._initialize_firebase()
        return cls._instance

    def _initialize_firebase(self):
        try:
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            cert_path = os.path.join(base_dir, 'config', 'serviceAccountKey.json')
            
            if not firebase_admin._apps and os.path.exists(cert_path):
                cred = credentials.Certificate(cert_path)
                firebase_admin.initialize_app(cred)
                self.db = firestore.client()
                print("🟢 Firebase connection established successfully.")
            else:
                self.db = None
                print("⚠️ Firebase key file not configured. Switching to Local Demo Mode.")
        except Exception as e:
            print(f"🔴 Firebase Initialization Error: {str(e)}")
            self.db = None

    def get_teachers_schedule(self):
        """Fetch all teacher schedules (From Firebase or fallback Demo Data)."""
        if self.db:
            try:
                docs = self.db.collection('schedules').stream()
                schedules = []
                for doc in docs:
                    data = doc.to_dict()
                    data['id'] = doc.id
                    schedules.append(data)
                if schedules:
                    return schedules
            except Exception as e:
                print(f"Error fetching data from Firebase: {str(e)}")

        # 🎯 FALLBACK DEMO DATA (ফায়ারবেস না থাকলেও টেবিলে ডাটা দেখাবে)
        return [
            {
                "teacher_name": "Dr. Ariful Islam",
                "department": "Computer Science & Engineering",
                "slots": [
                    {"start_time": "10:00 AM", "end_time": "11:30 AM", "is_booked": False},
                    {"start_time": "02:00 PM", "end_time": "03:30 PM", "is_booked": True}
                ]
            },
            {
                "teacher_name": "Prof. Mahfuzur Rahman",
                "department": "Software Engineering",
                "slots": [
                    {"start_time": "11:30 AM", "end_time": "01:00 PM", "is_booked": False},
                    {"start_time": "03:30 PM", "end_time": "05:00 PM", "is_booked": False}
                ]
            },
            {
                "teacher_name": "Nusrat Jahan",
                "department": "Electrical & Electronic Eng.",
                "slots": [
                    {"start_time": "09:00 AM", "end_time": "10:30 AM", "is_booked": True}
                ]
            }
        ]