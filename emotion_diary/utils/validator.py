
from datetime import datetime


class Validator:
    
    def __init__(self, emotion_keywords):
        """
        Initialize validator.
        Args:
            emotion_keywords (list): valid emotion keywords
        """
        self.emotion_keywords = emotion_keywords
    
    def validate_emotion(self, emotion):
        """
        Validate emotion keyword.
        Args:
            emotion (str): emotion keyword
        Returns:
            tuple: (is valid, message)
        """
        if not emotion or emotion.strip() == "":
            return False, "Emotion keyword cannot be empty."
        
        emotion = emotion.strip()
        if emotion not in self.emotion_keywords:
            return False, f"Emotion keyword '{emotion}' is not in the preset list."
        
        return True, "Validation passed."
    
    def validate_reason(self, reason):
        """
        Validate reason.
        Args:
            reason (str): reason for the emotion
        Returns:
            tuple: (is valid, message)
        """
        if not reason or reason.strip() == "":
            return False, "Reason for the emotion cannot be empty."
        
        if len(reason.strip()) < 3:
            return False, "Reason description must be at least 3 characters."
        
        return True, "Validation passed."
    
    def validate_behavior(self, behavior):
        """
        Validate behavior field.
        Args:
            behavior (str): corresponding behavior
        Returns:
            tuple: (is valid, message)
        """
        if not behavior or behavior.strip() == "":
            return False, "Behavior cannot be empty."
        
        if len(behavior.strip()) < 2:
            return False, "Behavior description must be at least 2 characters."
        
        return True, "Validation passed."
    
    def validate_date(self, date_str):
        """
        Validate date format.
        Args:
            date_str (str): date string
        Returns:
            tuple: (is valid, message)
        """
        if not date_str or date_str.strip() == "":
            return False, "Date cannot be empty."
        parts = date_str.strip().split('-')
        if len(parts) != 3 or not all(p.isdigit() for p in parts):
            return False, "Date format is incorrect; must be YYYY-MM-DD."
        y, m, d = parts
        if len(y) != 4 or len(m) != 2 or len(d) != 2:
            return False, "Date format is incorrect; must be YYYY-MM-DD."
        try:
            parsed_date = datetime.strptime(date_str.strip(), "%Y-%m-%d")
        except ValueError:
            return False, "Date does not exist. Please check year, month, day."
        today = datetime.now().date()
        if parsed_date.date() > today:
            return False, "Date cannot be in the future."
        return True, "Validation passed."
    
    def validate_username(self, username):
        """
        Validate username.
        Args:
            username (str): username
        Returns:
            tuple: (is valid, message)
        """
        if not username or username.strip() == "":
            return False, "Username cannot be empty."
        
        username = username.strip()
        if len(username) < 2:
            return False, "Username must be at least 2 characters."
        
        if len(username) > 20:
            return False, "Username cannot be more than 20 characters."
        
        # Check special characters
        special_chars = "!@#$%^&*()+=[]{}|;:,.<>?"
        for char in username:
            if char in special_chars:
                return False, "Username cannot contain special characters."
        
        return True, "Validation passed."
    def validate_record_data(self, emotion, reason, behavior, date, user):
        """
        Validate data of a full record.
        Args:
            emotion (str): emotion keyword
            reason (str): reason
            behavior (str): behavior
            date (str): date
            user: user object
        Returns:
            tuple: (is valid, list of error messages)
        """
        errors = []
        
        # Validate each field
        is_valid, error = self.validate_emotion(emotion)
        if not is_valid:
            errors.append(error)
        
        is_valid, error = self.validate_reason(reason)
        if not is_valid:
            errors.append(error)
        
        is_valid, error = self.validate_behavior(behavior)
        if not is_valid:
            errors.append(error)
        
        is_valid, error = self.validate_date(date)
        if not is_valid:
            errors.append(error)
        
        if errors:
            return False, errors
        else:
            return True, ["All validation passed."]