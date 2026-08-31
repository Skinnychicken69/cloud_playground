import json

class LogAnalyzer:
    def __init__(self, log_file="cloud_monitor_log.json"):
        self.log_file = log_file

    def load_logs(self):
        try:
            with open(self.log_file, "r") as file:
                return json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            print(f"[!] Unable to load or parse '{self.log_file}'. Make sure logs exist.")
            return []

    def analyze(self):
        logs = self.load_logs()
        if not logs:
            return

        total_entries = len(logs)
        
        # Safely convert temperatures to integers
        temperatures = [int(entry['temperature_c']) for entry in logs]
        avg_temp = sum(temperatures) / total_entries
        
        # Find entry with highest temperature
        hottest_entry = max(logs, key=lambda x: int(x['temperature_c']))

        print("\n" + "="*40)
        print("         CLOUD LOG ANALYZER")
        print("="*40)
        print(f" Total Log Entries Processed : {total_entries}")
        print(f" Average Temperature Recorded: {avg_temp:.1f}°C")
        print(f" Peak Temperature Recorded   : {int(hottest_entry['temperature_c'])}°C in {hottest_entry['city'].capitalize()}")
        print("="*40 + "\n")

if __name__ == "__main__":
    analyzer = LogAnalyzer()
    analyzer.analyze()
