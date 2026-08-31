import requests
import json
from datetime import datetime

class CloudAPIMonitor:
    def __init__(self, cities_list, log_file="cloud_monitor_log.json"):
        # We now accept a list of cities instead of just one string
        self.cities = cities_list
        self.log_file = log_file

    def fetch_data(self, city):
        api_url = f"https://wttr.in/{city}?format=j1"
        print(f"[*] Querying Cloud API for location: {city}...")
        try:
            response = requests.get(api_url, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as error:
            print(f"[!] API Error for {city}: {error}")
            return None

    def log_report(self, record_data):
        try:
            with open(self.log_file, "r") as file:
                logs = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            logs = []

        logs.append(record_data)

        with open(self.log_file, "w") as file:
            json.dump(logs, file, indent=4)

    def process_all_cities(self):
        # Loop through every city in our list
        for city in self.cities:
            data = self.fetch_data(city)
            if not data:
                continue

            current_condition = data['current_condition'][0]
            temp_c = current_condition['temp_C']
            humidity = current_condition['humidity']
            weather_desc = current_condition['weatherDesc'][0]['value']
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            print(f" -> {city.capitalize()}: {temp_c}°C, {weather_desc}")

            log_data = {
                "timestamp": timestamp,
                "city": city.lower(),
                "temperature_c": int(temp_c),
                "humidity": int(humidity),
                "condition": weather_desc
            }
            
            self.log_report(log_data)
        
        print(f"\n[+] All targets processed and appended to '{self.log_file}'!")

if __name__ == "__main__":
    print("=== CLOUD API MONITOR CLI ===")
    print("Enter city names separated by commas (e.g., London, Tokyo, Kathmandu)")
    print("Or type 'exit' to quit.\n")

    user_input = input("Enter target cities: ").strip()

    if user_input.lower() == 'exit' or not user_input:
        print("[*] Exiting Cloud API Monitor. Goodbye!")
    else:
        # Split user input string by commas into a clean list
        cities_list = [city.strip() for city in user_input.split(",") if city.strip()]
        
        if cities_list:
            monitor = CloudAPIMonitor(cities_list)
            monitor.process_all_cities()
        else:
            print("[!] No valid cities entered.")
