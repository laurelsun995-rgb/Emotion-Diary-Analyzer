
import sys
import os

# Add parent directory to Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from emotion_record import EmotionRecord
from user import User
from utils.file_handler import FileHandler
from utils.validator import Validator
from emotion_statistics import StatisticsCalculator


def test_emotion_record():
    print("Testing EmotionRecord class...")
    # Create a test record
    record = EmotionRecord("user_001", "2024-01-15", "happy", "passed the exam", "celebrated with friends")
    # Test to_dict method
    record_dict = record.to_dict()
    print(f"Record dict: {record_dict}")
    # Test validate method
    emotion_keywords = ["happy", "sad", "angry"]
    is_valid, error = record.validate(emotion_keywords)
    print(f"Validation result: {is_valid}, {error}")
    print("EmotionRecord class test complete!\n")


def test_user():
    """Test User class."""
    print("Testing User class...")
    
    # Create test user
    user = User("test_user", "testpass")
    print(f"User info: {user}")
    
    # Create test records
    record1 = EmotionRecord(user.user_id, "2024-01-15", "happy", "passed the exam", "celebrated with friends")
    record2 = EmotionRecord(user.user_id, "2024-01-15", "excited", "got a gift", "shared with friends")
    
    # Add records
    user.add_record(record1)
    user.add_record(record2)
    
    print(f"After adding, user record count: {len(user.records)}")
    print(f"Today's record count: {user.get_daily_record_count('2024-01-15')}")
    
    print("User class test complete!\n")


def test_file_handler():
    """Test FileHandler class."""
    print("Testing FileHandler...")
    
    file_handler = FileHandler()
    
    # Test loading keywords
    keywords = file_handler.load_emotion_keywords()
    print(f"Loaded keyword count: {len(keywords)}")
    print(f"First 5 keywords: {keywords[:5]}")
    
    print("FileHandler test complete!\n")


def test_validator():
    """Test Validator class."""
    print("Testing Validator...")
    
    emotion_keywords = ["happy", "sad", "angry", "calm"]
    validator = Validator(emotion_keywords)
    
    # Emotion validation
    is_valid, error = validator.validate_emotion("happy")
    print(f"Emotion validation (happy): {is_valid}, {error}")
    
    is_valid, error = validator.validate_emotion("nonexistent")
    print(f"Emotion validation (nonexistent): {is_valid}, {error}")
    
    # Username validation
    is_valid, error = validator.validate_username("test_user")
    print(f"Username validation (test_user): {is_valid}, {error}")
    
    print("Validator class test complete!\n")


def test_statistics():
    """Test StatisticsCalculator class."""
    print("Testing StatisticsCalculator...")
    
    # Create test records
    records = [
        EmotionRecord("user_001", "2024-01-15", "happy", "passed exam", "celebrate"),
        EmotionRecord("user_001", "2024-01-15", "excited", "got a gift", "share"),
        EmotionRecord("user_001", "2024-01-16", "sad", "failed exam", "think alone"),
        EmotionRecord("user_001", "2024-01-16", "angry", "misunderstood", "argue"),
        EmotionRecord("user_001", "2024-01-17", "happy", "solved a problem", "celebrate")
    ]
    
    # Create statistics calculator
    calculator = StatisticsCalculator(records)
    
    # Test emotion trend
    trend = calculator.calculate_emotion_trend(7)
    print(f"Emotion trend: {trend}")
    
    # Test Top behaviors
    top_behaviors = calculator.get_top_behaviors(3)
    print(f"Top 3 behaviors: {top_behaviors}")
    
    print("StatisticsCalculator test complete!\n")


def run_all_tests():
    """Run all tests."""
    print("Starting all tests...\n")
    
    try:
        test_emotion_record()
        test_user()
        test_file_handler()
        test_validator()
        test_statistics()
        
        print("All tests completed! ✅")
    except Exception as e:
        print(f"Error during testing: {e}")


if __name__ == "__main__":
    run_all_tests()
