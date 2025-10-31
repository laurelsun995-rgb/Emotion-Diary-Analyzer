
from datetime import datetime, timedelta


class StatisticsCalculator:
    
    def __init__(self, records):
        """Initialize statistics calculator.
        Args:
            records (list): list of emotion records
        """
        self.records = records
    
    def calculate_emotion_trend(self, days=7):
        """Calculate emotion trend.
        Args:
            days (int): days to analyze, default 7
        Returns:
            dict: emotion trend statistics
        """
        # Get records in the given date window
        end_date = datetime.now().date()
        start_date = end_date - timedelta(days=days-1)
        
        recent_records = []
        for record in self.records:
            record_date = datetime.strptime(record.date, "%Y-%m-%d").date()
            if start_date <= record_date and record_date <= end_date:
                recent_records.append(record)
        
        # Calculate emotion distribution
        emotion_counter = {}
        for record in recent_records:
            emotion = record.emotion
            if emotion in emotion_counter:
                emotion_counter[emotion] += 1
            else:
                emotion_counter[emotion] = 1
        total_records = len(recent_records)
        
        # Calculate percentages
        emotion_percentages = {}
        for emotion, count in emotion_counter.items():
            if total_records > 0:
                percentage = count / total_records * 100
            else:
                percentage = 0
            emotion_percentages[emotion] = round(percentage, 1)
        
        return {
            "period": f"Last {days} days",
            "total_records": total_records,
            "emotion_distribution": emotion_percentages,
            "most_common_emotion": (max(emotion_counter.items(), key=lambda x: x[1]) if emotion_counter else None)
        }
    
    def get_emotion_distribution(self, start_date=None, end_date=None):
        """Get emotion distribution stats.
        Args:
            start_date (str): start date
            end_date (str): end date
        Returns:
            dict: emotion distribution statistics
        """
        # Filter records in date range
        filtered_records = self._filter_records_by_date(start_date, end_date)
        
        # Count distribution
        emotion_counter = {}
        for record in filtered_records:
            emotion = record.emotion
            if emotion in emotion_counter:
                emotion_counter[emotion] += 1
            else:
                emotion_counter[emotion] = 1
        total_records = len(filtered_records)
        
        # Calculate percentages
        emotion_percentages = {}
        for emotion, count in emotion_counter.items():
            if total_records > 0:
                percentage = count / total_records * 100
            else:
                percentage = 0
            emotion_percentages[emotion] = round(percentage, 1)
        
        return {
            "total_records": total_records,
            "emotion_distribution": emotion_percentages,
            "emotion_counts": dict(emotion_counter)
        }
    
    def get_top_behaviors(self, limit=3, start_date=None, end_date=None):
        """Get top behavior stats.
        Args:
            limit (int): number of behaviors to return
            start_date (str): start date
            end_date (str): end date
        Returns:
            list: list of top N behaviors
        """
        # Filter records in date range
        filtered_records = self._filter_records_by_date(start_date, end_date)
        
        # Count behaviors
        behavior_counter = {}
        for record in filtered_records:
            behavior = record.behavior
            if behavior in behavior_counter:
                behavior_counter[behavior] += 1
            else:
                behavior_counter[behavior] = 1
        
        # Sort and slice top N
        sorted_behaviors = sorted(behavior_counter.items(), key=lambda x: x[1], reverse=True)
        top_behaviors = sorted_behaviors[:limit]
        
        return [
            {
                "behavior": behavior,
                "count": count,
                "percentage": round(count / len(filtered_records) * 100, 1) if filtered_records else 0
            }
            for behavior, count in top_behaviors
        ]
    
    def get_behavior_reasons(self, behavior, start_date=None, end_date=None):
        """Get main reasons for a given behavior.
        Args:
            behavior (str): behavior name
            start_date (str): start date
            end_date (str): end date
        Returns:
            list: list of main reasons with counts
        """
        # Filter records in date range
        filtered_records = self._filter_records_by_date(start_date, end_date)
        
        # Filter by behavior
        behavior_records = []
        for record in filtered_records:
            if record.behavior == behavior:
                behavior_records.append(record)
        
        # Count reasons
        reason_counter = {}
        for record in behavior_records:
            reason = record.reason
            if reason in reason_counter:
                reason_counter[reason] += 1
            else:
                reason_counter[reason] = 1
        
        # Sort all reasons
        sorted_reasons = sorted(reason_counter.items(), key=lambda x: x[1], reverse=True)
        
        # Build result
        result = []
        for reason, count in sorted_reasons:
            item = {
                "reason": reason,
                "count": count
            }
            result.append(item)
        
        return result
    
    def get_monthly_statistics(self, year, month):
        """Get monthly statistics.
        Args:
            year (int): year
            month (int): month
        Returns:
            dict: statistics for the month
        """
        # Build month start/end (end is last day of that month, inclusive)
        start_date = f"{year:04d}-{month:02d}-01"
        if month == 12:
            next_month_start = f"{year+1:04d}-01-01"
        else:
            next_month_start = f"{year:04d}-{month+1:02d}-01"
        # Compute month's last day string
        from datetime import datetime as _dt, timedelta as _td
        last_day = (_dt.strptime(next_month_start, "%Y-%m-%d") - _td(days=1)).strftime("%Y-%m-%d")
        end_date = last_day
        
        # Get monthly records
        monthly_records = self._filter_records_by_date(start_date, end_date)
        
        # Calculate statistics
        emotion_distribution = self.get_emotion_distribution(start_date, end_date)
        top_behaviors = self.get_top_behaviors(3, start_date, end_date)
        
        return {
            "year": year,
            "month": month,
            "total_records": len(monthly_records),
            "emotion_distribution": emotion_distribution["emotion_distribution"],
            "top_behaviors": top_behaviors,
            "behavior_reasons": {
                behavior["behavior"]: self.get_behavior_reasons(behavior["behavior"], start_date, end_date)
                for behavior in top_behaviors
            }
        }
    
    def _filter_records_by_date(self, start_date=None, end_date=None):
        """Filter records by date range.
        Args:
            start_date (str): start date
            end_date (str): end date
        Returns:
            list: filtered records
        """
        def _normalize(date_str: str) -> str:
            if not date_str:
                return date_str
            parts = date_str.strip().split('-')
            if len(parts) != 3:
                return date_str.strip()
            y = parts[0]
            m = parts[1].zfill(2)
            d = parts[2].zfill(2)
            return f"{y}-{m}-{d}"

        n_start = _normalize(start_date) if start_date else None
        n_end = _normalize(end_date) if end_date else None

        filtered_records = []
        
        for record in self.records:
            record_date = record.date
            n_record = _normalize(record_date)
            
            # Check start date (inclusive)
            if n_start and n_record < n_start:
                continue
            
            # Check end date (inclusive)
            if n_end and n_record > n_end:
                continue
            
            filtered_records.append(record)
        
        return filtered_records
    
    def get_weekly_summary(self):
        """Get weekly summary.
        Returns:
            dict: weekly summary data
        """
        return self.calculate_emotion_trend(7)
    
    def get_monthly_summary(self):
        """Get monthly summary.
        Returns:
            dict: monthly summary data
        """
        now = datetime.now()
        return self.get_monthly_statistics(now.year, now.month)
