
import json
import os


class FileHandler:
    
    def __init__(self, data_dir="data"):
        """
        Initialize file handler.
        Args:
            data_dir (str): data folder path
        """
        # Get script directory (not cwd)
        script_dir = os.path.dirname(os.path.abspath(__file__))
        # utils dir -> emotion_diary dir
        emotion_diary_dir = os.path.dirname(script_dir)
        # Data folder in emotion_diary
        self.data_dir = os.path.join(emotion_diary_dir, data_dir)
        self.users_file = os.path.join(self.data_dir, "users.json")
        self.records_file = os.path.join(self.data_dir, "records.json")
        self.goals_file = os.path.join(self.data_dir, "goals.json")
        self.emotion_keywords_file = os.path.join(self.data_dir, "emotion_keywords.txt")
    
    def load_emotion_keywords(self):
        """
        Load emotion keyword list.
        Returns:
            list: list of keywords
        """
        try:
            with open(self.emotion_keywords_file, 'r', encoding='utf-8') as f:
                content = f.read().strip()
                # Split by comma and remove whitespace/newlines
                keywords = []
                for line in content.split('\n'):
                    line_keywords = [keyword.strip() for keyword in line.split(',') if keyword.strip()]
                    keywords.extend(line_keywords)
                return keywords
        except FileNotFoundError:
            print(f"Error: Keyword file not found: {self.emotion_keywords_file}")
            return []
        except Exception as e:
            print(f"Error reading keyword file: {e}")
            return []
    
    def load_users(self):
        """
        Load user data.
        Returns:
            list: list of users
        """
        try:
            with open(self.users_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get("users", [])
        except FileNotFoundError:
            print(f"User file does not exist. Creating new file.")
            return []
        except json.JSONDecodeError:
            print(f"User file format error.")
            return []
        except Exception as e:
            print(f"Error reading user file: {e}")
            return []
    
    def save_users(self, users_data):
        """
        Save user data.
        Args:
            users_data (list): user data list
        Returns:
            bool: whether save succeeded
        """
        try:
            # Ensure data folder exists
            os.makedirs(self.data_dir, exist_ok=True)
            data = {"users": users_data}
            with open(self.users_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"Error saving user file: {e}")
            return False
    
    def load_records(self):
        """
        Load record data.
        Returns:
            list: list of records
        """
        try:
            with open(self.records_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get("records", [])
        except FileNotFoundError:
            print(f"Record file does not exist. Creating new file.")
            return []
        except json.JSONDecodeError:
            print(f"Record file format error.")
            return []
        except Exception as e:
            print(f"Error reading record file: {e}")
            return []
    
    def save_records(self, records_data):
        """
        Save record data.
        Args:
            records_data (list): record data list
        Returns:
            bool: whether save succeeded
        """
        try:
            # Ensure data folder exists
            os.makedirs(self.data_dir, exist_ok=True)
            data = {"records": records_data}
            with open(self.records_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"Error saving record file: {e}")
            return False
    
    def load_goals(self):
        """
        Load goal data.
        Returns:
            list: list of goals
        """
        try:
            with open(self.goals_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get("goals", [])
        except FileNotFoundError:
            print(f"Goal file does not exist. Creating new file.")
            return []
        except json.JSONDecodeError:
            print(f"Goal file format error.")
            return []
        except Exception as e:
            print(f"Error reading goal file: {e}")
            return []
    
    def save_goals(self, goals_data):
        """
        Save goal data.
        Args:
            goals_data (list): goal data list
        Returns:
            bool: whether save succeeded
        """
        try:
            # Ensure data folder exists
            os.makedirs(self.data_dir, exist_ok=True)
            data = {"goals": goals_data}
            with open(self.goals_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"Error saving goal file: {e}")
            return False
