import requests
import json
from datetime import datetime

class CloudAPIMonitor:
    def __init__(self, city_name, log_file="cloud_monitor_log.json"):
        self.city = city_name
        self.api_url = f"https://wttr.in/{self.city}?format=j1"
        self.log_file = log_file

    def fetch_data(self):
        print(f"[*] Querying Cloud API for location: {self.city}...")
        try:
            response = requests.get(self.api_url, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as error:
            print(f"[!] API Error encountered: {error}")
            return None

    def log_report(self, record_data):
        logs = []
        try:
            with open(self.log_file, "r") as file:
                logs = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            logs = []

        logs.append(record_data)

        with open(self.log_file, "w") as file:
            json.dump(logs, file, indent=4)
            
        print(f"[+] Report successfully saved to '{self.log_file}'!")

    def parse_and_display(self, data):
        if not data:
            print("[!] No data available to parse.")
            return

        current_condition = data['current_condition'][0]
        temp_c = current_condition['temp_C']
        humidity = current_condition['humidity']
        weather_desc = current_condition['weatherDesc'][0]['value']
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        print("\n" + "="*40)
        print(f" CLOUD MONITORING REPORT | {timestamp}")
        print("="*40)
        print(f" Target City  : {self.city.capitalize()}")
        print(f" Temperature  : {temp_c}°C")
        print(f" Humidity     : {humidity}%")
        print(f" Condition    : {weather_desc}")
        print("="*40 + "\n")

        log_data = {
            "timestamp": timestamp,
            "city": self.city,
            "temperature_c": temp_c,
            "humidity": humidity,
            "condition": weather_desc
        }
        
        self.log_report(log_data)

if __name__ == "__main__":
    monitor = CloudAPIMonitor("London")
    raw_data = monitor.fetch_data()
    monitor.parse_and_display(raw_data)
