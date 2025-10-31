import os        # OS path utilities
import sys       # sys.path manipulation utilities
from datetime import datetime, timedelta  # Date/time helpers

# === Add current directory to module search path ===
# Ensures imports work regardless of working directory
# Example: from emotion_record import EmotionRecord
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# === Project modules ===
from emotion_record import EmotionRecord        # Emotion record class
from user import User                           # User class
from utils.file_handler import FileHandler      # File I/O utilities
from utils.validator import Validator           # Input validator
from emotion_statistics import StatisticsCalculator  # Statistics engine


class EmotionDiaryApp:
    
    def __init__(self):
        """Initialize application."""
        self.file_handler = FileHandler()
        self.emotion_keywords = self.file_handler.load_emotion_keywords()
        self.validator = Validator(self.emotion_keywords)
        self.current_user = None
        self.users_data = self.file_handler.load_users()
        self.records_data = self.file_handler.load_records()
    
    def run(self):
        """Run main loop."""
        print("=== Welcome to Emotion Diary Analyzer ===")
        
        while True:
            self.show_main_menu()
            choice = input("please choose (1-6): ").strip()
            
            if choice == "1":
                # If not logged in: login/register; if logged in: logout
                if self.current_user is None:
                    self.login_or_register()
                else:
                    self.logout()
            elif choice == "2":
                self.add_emotion_record()
            elif choice == "3":
                self.view_daily_records()
            elif choice == "4":
                self.view_statistics()
            elif choice == "5":
                self.generate_monthly_report()
            elif choice == "6":
                self.exit_app()
            else:
                print("Invalid choice. Please try again!")
    
    def show_main_menu(self):
        """Show main menu"""
        print("\n" + "="*50)
        if self.current_user is None:
            print("1. Login/Register")
        else:
            print(f"1. Logout ({self.current_user.username})")
        print("2. Add emotion record")
        print("3. View records of a day")
        print("4. View statistics")
        print("5. Generate monthly report (option to set a goal)")
        print("6. Exit")
        print("="*50)
    
    def login_or_register(self):
        """Login or register"""
        print("\n=== Login / Register ===")
        # Username input and validation; 0 to go back
        while True:
            username = input("Enter username (0 to go back): ").strip()
            if username == "0":
                print("Cancelled.")
                return
            is_valid, error = self.validator.validate_username(username)
            if not is_valid:
                print(f"Error: {error}. Please try again.")
                continue
            break
        
        # Find existing user by username
        existing_user = None
        for user_data in self.users_data:
            if user_data["username"] == username:
                existing_user = user_data
                break
        
        if existing_user:
            # Existing user: require password (loop, 0 to cancel)
            while True:
                password = input("Enter password (0 to cancel): ").strip()
                if password == "0":
                    print("Login cancelled.")
                    return
                if password == existing_user.get("password"):
                    # Password correct, load user
                    self.current_user = User(username, password)
                    self.current_user.user_id = existing_user["user_id"]
                    self.load_user_records()
                    print(f"Welcome back, {username}!")
                    break
                else:
                    print("Wrong password. Please try again.")
        else:
            # Create new user
            while True:
                password = input("Enter password: ").strip()
                password_confirm = input("Confirm password: ").strip()
                if password != password_confirm:
                    print("Passwords do not match. Please try again.")
                    continue
                if not password or len(password) < 3:
                    print("Password must be at least 3 characters. Please try again.")
                    continue
                break
            
            # Create user after validation
            self.current_user = User(username, password)
            self.users_data.append(self.current_user.to_dict())
            self.file_handler.save_users(self.users_data)
            print(f"Registration successful, welcome {username}!")
    
    def load_user_records(self):
        """Load user records """
        if not self.current_user:
            return
        
        user_records = []
        for record_data in self.records_data:
            if record_data["user_id"] == self.current_user.user_id:
                record = EmotionRecord(
                    record_data["user_id"],
                    record_data["date"],
                    record_data["emotion"],
                    record_data["reason"],
                    record_data["behavior"]
                )
                record.record_id = record_data["record_id"]
                record.created_at = record_data["created_at"]
                user_records.append(record)
        
        self.current_user.records = user_records
    
    def add_emotion_record(self):
        """Add emotion record"""
        if not self.current_user:
            print("Please log in first.")
            return
        
        print("\n=== Add Emotion Record ===")
        
        # Display available keywords
        print("\nAvailable emotion keywords:")
        if self.emotion_keywords:
            # Show keywords, 8 per line
            per_line = 8
            for start in range(0, len(self.emotion_keywords), per_line):
                line_keywords = self.emotion_keywords[start:start + per_line]
                print("  " + ", ".join(line_keywords))
        else:
            print("   (Keyword list is empty)")
        
        # Get user inputs
        emotion = input("\nEnter emotion keyword: ").strip()
        reason = input("Enter the reason: ").strip()
        behavior = input("Enter the behavior: ").strip()
        
        # Get date (default today)
        today = datetime.now().strftime("%Y-%m-%d")
        date_input = input(f"Enter date (default today {today}): ").strip()
        date = date_input if date_input else today
        
        # Validate inputs
        is_valid, errors = self.validator.validate_record_data(
            emotion, reason, behavior, date, self.current_user
        )
        
        if not is_valid:
            print("Validation failed:")
            for error in errors:
                print(f"  - {error}")
            return
        
        # Create record
        record = EmotionRecord(
            self.current_user.user_id,
            date,
            emotion,
            reason,
            behavior
        )
        
        # Append to user records and persist
        if self.current_user.add_record(record):
            # Save to storage
            self.records_data.append(record.to_dict())
            self.file_handler.save_records(self.records_data)
            print("Record added.")
        else:
            print("Failed to add record.")
    
    def view_daily_records(self):
        """View records of a specific day"""
        if not self.current_user:
            print("Please log in first.")
            return
        
        if not self.current_user.records:
            print("No records yet.")
            return
        
        while True:
            date_str = input("Enter date to query (YYYY-MM-DD): ").strip()
            is_valid, error = self.validator.validate_date(date_str)
            if not is_valid:
                print(f"Invalid date: {error}. Please try again.")
                continue
            break
        
        day_records = []
        for r in self.current_user.records:
            if r.date == date_str:
                day_records.append(r)
        print(f"\n📅 Records on {date_str} (total {len(day_records)}):")
        if not day_records:
            print("   No records.")
            return
        for i in range(len(day_records)):
            r = day_records[i]
            print(f"{i+1}. Emotion: {r.emotion}")
            print(f"   Reason: {r.reason}")
            print(f"   Behavior: {r.behavior}")
            print(f"   Created at: {r.created_at}")
    
    def view_statistics(self):
        """View statistics"""
        if not self.current_user:
            print("Please log in first.")
            return
        
        if not self.current_user.records:
            print("No records yet.")
            return
        
        print("\n=== Statistics ===")
        
        # Create statistics calculator
        calculator = StatisticsCalculator(self.current_user.records)
        
        # Choose range 
        while True:
            print("\nChoose range:")
            print("1. Last 7 days")
            print("2. Custom date range")
            print("0. Back to menu")
            choice = input("Enter choice (1/2/0): ").strip()
            if choice in ("0", "1", "2"):
                break
            print("Invalid choice. Please try again.")
        if choice == "0":
            return
        
        # Unify time window variables (for Top3)
        range_start, range_end = None, None
        total_in_range = 0

        if choice == "1":
            # Show last-7-days summary
            weekly_summary = calculator.get_weekly_summary()
            print(f"\n📊 {weekly_summary['period']} trend:")
            print(f"   Total records: {weekly_summary['total_records']}")
            # Compute last-7-days start/end for Top3
            end_date_obj = datetime.now().date()
            start_date_obj = end_date_obj - timedelta(days=6)
            range_start = start_date_obj.strftime("%Y-%m-%d")
            range_end = end_date_obj.strftime("%Y-%m-%d")
            total_in_range = weekly_summary['total_records']
            
            if weekly_summary['emotion_distribution']:
                print("   Emotion distribution:")
                for emotion, percentage in weekly_summary['emotion_distribution'].items():
                    print(f"     {emotion}: {percentage}%")
        elif choice == "2":
            # Custom date range
            while True:
                start_date = input("Enter start date (YYYY-MM-DD): ").strip()
                end_date = input("Enter end date (YYYY-MM-DD): ").strip()

                ok_s, err_s = self.validator.validate_date(start_date)
                if not ok_s:
                    print(f"Invalid start date: {err_s}. Please try again.")
                    continue
                ok_e, err_e = self.validator.validate_date(end_date)
                if not ok_e:
                    print(f"Invalid end date: {err_e}. Please try again.")
                    continue
                # Validator enforces format/validity; here compare ordering only
                if start_date > end_date:
                    print("Start date cannot be after end date. Please try again.")
                    continue
                break
            
            # Print stats
            dist = calculator.get_emotion_distribution(start_date, end_date)
            print(f"\n📊 {start_date} to {end_date} stats:")
            print(f"   Total records: {dist['total_records']}")
            range_start, range_end = start_date, end_date
            total_in_range = dist['total_records']
            if dist['emotion_distribution']:
                print("   Emotion distribution:")
                for emotion, percentage in dist['emotion_distribution'].items():
                    print(f"     {emotion}: {percentage}%")
        else:
            print("Invalid choice")
            return
        
        # Show Top3 behaviors (use same window)
        if total_in_range == 0:
            # If no records, skip Top3
            return
        top_behaviors = calculator.get_top_behaviors(3, range_start, range_end)
        if top_behaviors:
            print(f"\n🏆 Top 3 behaviors:")
            for i in range(len(top_behaviors)):
                behavior_info = top_behaviors[i]
                print(f"   {i+1}. {behavior_info['behavior']} ({behavior_info['count']} times, {behavior_info['percentage']}%)")
    
    def generate_monthly_report(self):
        """Generate monthly report"""
        if not self.current_user:
            print("Please log in first.")
            return
        
        if not self.current_user.records:
            print("No records yet.")
            return
        
        print("\n=== Generate Monthly Report ===")
        
        
        now = datetime.now()
        # Ensure valid inputs
        while True:
            year_input = input(f"Enter year (default {now.year}): ").strip()
            if year_input == "":
                year = now.year
                break
            if year_input.isdigit():
                year = int(year_input)
                break
            print("Year must be numeric. Please try again.")
        while True:
            month_input = input(f"Enter month (default {now.month}): ").strip()
            if month_input == "":
                month = now.month
                break
            if month_input.isdigit():
                month = int(month_input)
                if month >= 1 and month <= 12:
                    break
            print("Month must be a number between 1 and 12. Please try again.")
        
        # Generate monthly stats
        calculator = StatisticsCalculator(self.current_user.records)
        monthly_stats = calculator.get_monthly_statistics(year, month)
        
        print(f"\n📈 {year}-{month} Monthly Report")
        print("="*40)
        print(f"Total records: {monthly_stats['total_records']}")
        
        # Emotion distribution
        if monthly_stats['emotion_distribution']:
            print(f"\n😊 Emotion distribution:")
            for emotion, percentage in monthly_stats['emotion_distribution'].items():
                print(f"   {emotion}: {percentage}%")
        
        # Top 3 behaviors
        if monthly_stats['top_behaviors']:
            print(f"\n🎯 Top 3 behaviors:")
            for i in range(len(monthly_stats['top_behaviors'])):
                behavior_info = monthly_stats['top_behaviors'][i]
                print(f"   {i+1}. {behavior_info['behavior']} ({behavior_info['count']} times)")
                
                # Show reasons for the behavior
                reasons = monthly_stats['behavior_reasons'].get(behavior_info['behavior'], [])
                if reasons:
                    print(f"      Top reasons:")
                    for reason_info in reasons[:3]:  # show top 3 reasons
                        print(f"        - {reason_info['reason']} ({reason_info['count']} times)")
        
        # Evaluate last month's goal if exists
        self._evaluate_previous_goal(year, month)
        
        # Optional: set a goal based on this report
        if self._prompt_yes_no("\nSet a goal based on this report? (yes/no): "):
            self.set_goal(year, month, monthly_stats)

    def _month_range(self, year: int, month: int):
        """Return [start_date, end_date) range for the month as strings."""
        start_date = f"{year}-{month:02d}-01"
        if month == 12:
            end_date = f"{year+1}-01-01"
        else:
            end_date = f"{year}-{month+1:02d}-01"
        return start_date, end_date

    def _count_behavior_in_range(self, behavior: str, year: int, month: int) -> int:
        """Count occurrences of a behavior in a given year-month (date-object comparison; tolerant of non-zero-padded inputs)."""
        start_date_str, end_date_str = self._month_range(year, month)
        # Convert range boundaries to date objects
        start_date = datetime.strptime(start_date_str, "%Y-%m-%d").date()
        end_date = datetime.strptime(end_date_str, "%Y-%m-%d").date()
        count = 0
        for r in self.current_user.records:
            date_text = (r.date or "").strip()
            parsed = None
            try:
                parsed = datetime.strptime(date_text, "%Y-%m-%d").date()
            except ValueError:
                parts = date_text.split('-')
                if len(parts) == 3 and parts[0].isdigit() and parts[1].isdigit() and parts[2].isdigit():
                    normalized = f"{parts[0]}-{parts[1].zfill(2)}-{parts[2].zfill(2)}"
                    try:
                        parsed = datetime.strptime(normalized, "%Y-%m-%d").date()
                    except ValueError:
                        parsed = None
            if parsed is None:
                continue
            if start_date <= parsed and parsed < end_date and r.behavior == behavior:
                count += 1
        return count

    def _evaluate_previous_goal(self, year: int, month: int):
        """When generating current month's report, evaluate last month's goal if present."""
        # Compute previous month
        if month == 1:
            prev_year, prev_month = year - 1, 12
        else:
            prev_year, prev_month = year, month - 1
        goals = self.file_handler.load_goals()
        # Find the user's active goal from last month
        prev_goal = None
        for g in goals:
            if (
                g.get("user_id") == self.current_user.user_id
                and g.get("year") == prev_year
                and g.get("month") == prev_month
                and g.get("status", "active") == "active"
            ):
                prev_goal = g
                break
        if not prev_goal:
            return
        # Compare with current month data
        target_behavior = prev_goal["target_behavior"]
        replacement_behavior = prev_goal["replacement_behavior"]
        base_target = prev_goal.get("base_target_count", 0)
        base_replacement = prev_goal.get("base_replacement_count", 0)
        cur_target = self._count_behavior_in_range(target_behavior, year, month)
        cur_replacement = self._count_behavior_in_range(replacement_behavior, year, month)
        print("\n🧭 Last month goal evaluation:")
        print(f"   Target behavior: {target_behavior} | last month {base_target} → this month {cur_target}")
        print(f"   Replacement behavior: {replacement_behavior} | last month {base_replacement} → this month {cur_replacement}")
        improved = cur_target < base_target
        replacement_better = cur_replacement > cur_target
        print(f"   Target behavior decreased: {'Yes' if improved else 'No'}")
        print(f"   Behavior changed: {'Yes' if replacement_better else 'No'}")
        # Keep goal active so repeated reports still compare
        prev_goal["current_target_count"] = cur_target
        prev_goal["current_replacement_count"] = cur_replacement
        # Save
        for i in range(len(goals)):
            g = goals[i]
            if (
                g.get("user_id") == self.current_user.user_id
                and g.get("year") == prev_year
                and g.get("month") == prev_month
            ):
                goals[i] = prev_goal
                break
        self.file_handler.save_goals(goals)

    def set_goal(self, year: int, month: int, monthly_stats: dict):
        """Set a goal based on the report:
        - Pick one behavior from Top 3 as target
        - Set a replacement behavior
        - Save baseline counts for next month's evaluation
        """
        top_behaviors = monthly_stats.get("top_behaviors", [])
        if not top_behaviors:
            print("No top behaviors this month; cannot set a goal.")
            return
        print("\n=== Set Goal ===")
        print("Choose a target behavior (select from Top 3 by index):")
        for i in range(len(top_behaviors)):
            b = top_behaviors[i]
            print(f"  {i+1}. {b['behavior']} ({b['count']} times)")
        while True:
            sel = input("Enter index (1-3): ").strip()
            try:
                idx = int(sel)
            except ValueError:
                print("Please enter a number.")
                continue
            if idx < 1 or idx > len(top_behaviors):
                print("Index out of range. Please try again.")
                continue
            break
        target_behavior = top_behaviors[idx - 1]["behavior"]
        while True:
            replacement_behavior = input("Enter your replacement behavior (custom): ").strip()
            if not replacement_behavior:
                print("Replacement behavior cannot be empty. Please try again.")
                continue
            break
        # Compute baseline counts for target and replacement this month
        base_target_count = self._count_behavior_in_range(target_behavior, year, month)
        base_replacement_count = self._count_behavior_in_range(replacement_behavior, year, month)
        # Save to goals.json
        goals = self.file_handler.load_goals()
        goal = {
            "user_id": self.current_user.user_id,
            "year": year,
            "month": month,
            "target_behavior": target_behavior,
            "replacement_behavior": replacement_behavior,
            "base_target_count": base_target_count,
            "base_replacement_count": base_replacement_count,
            "status": "active",
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
        goals.append(goal)
        self.file_handler.save_goals(goals)
        print("Goal saved:")
        print(f"  Target behavior: {target_behavior} (baseline {base_target_count})")
        print(f"  Replacement behavior: {replacement_behavior} (baseline {base_replacement_count})")
    
    def logout(self):
        """Logout current user"""
        if self.current_user is None:
            print("No user is logged in.")
            return
        username = self.current_user.username
        self.current_user = None
        print(f"Logged out: {username}")
    
    def exit_app(self):
        """Exit application"""
        print("\nThanks for using Emotion Diary Analyzer!")
        print("Goodbye!")
        sys.exit(0)

    def _prompt_yes_no(self, message: str) -> bool:
        """Generic yes/no prompt. Returns True for yes, False for no."""
        while True:
            ans = input(message).strip().lower()
            if ans in ("y", "yes"):   # accept y/yes
                return True
            if ans in ("n", "no", ""):  # accept n/no; Enter means no
                return False
            print("Invalid input. Please enter yes or no (press Enter for no).")


def main():
    """Main function"""
    app = EmotionDiaryApp()
    app.run()


if __name__ == "__main__":
    main()
