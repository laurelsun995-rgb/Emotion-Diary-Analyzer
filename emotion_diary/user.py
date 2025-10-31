
import uuid
from datetime import datetime
from emotion_record import EmotionRecord


class User:
    
    def __init__(self, username, password):
        """Initialize a user.

        Args:
            username (str): username
            password (str): password
        """
        self.user_id = f"user_{str(uuid.uuid4())[:8]}"
        self.username = username
        self.password = password  # store password (should be hashed in real apps)
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.records = []  # user's emotion records
    
    def verify_password(self, input_password):
        """Verify a password.

        Args:
            input_password (str): input password

        Returns:
            bool: whether the password matches
        """
        return self.password == input_password
    
    def add_record(self, record):
        """Add an emotion record.

        Args:
            record (EmotionRecord): record to add

        Returns:
            bool: whether the add succeeded
        """
        # check daily limit
        daily_count = self.get_daily_record_count(record.date)
        if daily_count >= 5:
            print(f"Error: at most 5 records per day; you already have {daily_count} today.")
            return False
        
        # append to list
        self.records.append(record)
        return True
    
    def get_daily_record_count(self, date):
        """Get count of records for a specific date.

        Args:
            date (str): date (YYYY-MM-DD)

        Returns:
            int: number of records on that date
        """
        count = 0
        for record in self.records:
            if record.date == date:
                count += 1
        return count
    
    def get_daily_records(self, date):
        """Get all records for a specific date.

        Args:
            date (str): date (YYYY-MM-DD)

        Returns:
            list: list of records on that date
        """
        daily_records = []
        for record in self.records:
            if record.date == date:
                daily_records.append(record)
        return daily_records
    
    def get_records_by_date_range(self, start_date, end_date):
        """Get records within a date range.

        Args:
            start_date (str): start date
            end_date (str): end date

        Returns:
            list: records within the date range
        """
        filtered_records = []
        for record in self.records:
            if start_date <= record.date and record.date <= end_date:
                filtered_records.append(record)
        return filtered_records
    
    def get_all_records(self):
        """Get all records.

        Returns:
            list: all records
        """
        return self.records
    
    def to_dict(self):
        """Serialize user info to dict.

        Returns:
            dict: user dict
        """
        return {
            "user_id": self.user_id,
            "username": self.username,
            "password": self.password,
            "created_at": self.created_at,
            "record_count": len(self.records)
        }
    
    def __str__(self):
        """String representation of the user."""
        return f"UserID: {self.user_id}, Username: {self.username}, Records: {len(self.records)}"
