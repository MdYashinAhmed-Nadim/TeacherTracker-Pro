from datetime import datetime

class SlotEngine:
    """Core Business Logic Engine for Tracking Available Slots."""
    
    @staticmethod
    def calculate_free_slots(slots: list) -> list:
        """Filter out occupied time slots intelligently."""
        free_slots = []
        for slot in slots:
            if not slot.get('is_booked', False):
                free_slots.append(f"{slot.get('start_time')} - {slot.get('end_time')}")
        return free_slots

    @staticmethod
    def is_teacher_available_now(slots: list) -> bool:
        """Determines if teacher is currently free (Real-time evaluation)."""
        return len(SlotEngine.calculate_free_slots(slots)) > 0