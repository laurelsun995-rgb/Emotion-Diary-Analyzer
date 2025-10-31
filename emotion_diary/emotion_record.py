
import uuid
from datetime import datetime


class EmotionRecord:
    
    def __init__(self, user_id, date, emotion, reason, behavior):
        """
        Initialize emotion record.
        Args:
            user_id (str): user ID
            date (str): record date (YYYY-MM-DD)
            emotion (str): emotion keyword
            reason (str): reason for emotion
            behavior (str): corresponding behavior
        """
        self.record_id = str(uuid.uuid4())[:8]  # generate 8-char unique ID
        self.user_id = user_id
        self.date = date
        self.emotion = emotion
        self.reason = reason
        self.behavior = behavior
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def to_dict(self):
        """
        Convert record to dictionary.
        Returns:
            dict: dict with record fields
        """
        return {
            "record_id": self.record_id,
            "user_id": self.user_id,
            "date": self.date,
            "emotion": self.emotion,
            "reason": self.reason,
            "behavior": self.behavior,
            "created_at": self.created_at
        }
    
    def validate(self, emotion_keywords):
        """
        Validate record fields.
        Args:
            emotion_keywords (list): valid emotion keyword list
        Returns:
            tuple: (is valid, error message)
        """
        # Check if emotion is in keyword list
        if self.emotion not in emotion_keywords:
            return False, f"Emotion keyword '{self.emotion}' not in the preset list."
        
        # Check reason not empty
        if not self.reason or self.reason.strip() == "":
            return False, "The reason for emotion cannot be empty."
        
        # Check behavior not empty
        if not self.behavior or self.behavior.strip() == "":
            return False, "Behavior cannot be empty."
        
        # Check date format
        try:
            datetime.strptime(self.date, "%Y-%m-%d")
        except ValueError:
            return False, "Incorrect date format, should be YYYY-MM-DD."
        
        return True, "Validation passed."
    
    def __str__(self):
        """String representation of the record."""
        return f"RecordID: {self.record_id}, Date: {self.date}, Emotion: {self.emotion}, Reason: {self.reason}, Behavior: {self.behavior}"
