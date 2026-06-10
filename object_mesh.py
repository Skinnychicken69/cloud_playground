# Blueprint 1: The Car you already know
class Car:
    def __init__(self, model_name):
        self.model = model_name
        self.fuel = 40  # Starts with low fuel!

# Blueprint 2: The New Smart Gas Station
class SmartStation:
    def __init__(self, station_name):
        self.name = station_name

    # Look at this method! It takes an entire CAR OBJECT as an argument
    def refuel_vehicle(self, vehicle_to_fill):
        print(f"[{self.name}] Scanning vehicle...")
        
        # The station reaches inside the car object's backpack directly!
        if vehicle_to_fill.fuel < 100:
            vehicle_to_fill.fuel = 100
            print(f"[{self.name}] SUCCESS: {vehicle_to_fill.model} has been topped up to 100% fuel!")
        else:
            print(f"[{self.name}] {vehicle_to_fill.model} is already full.")

# ==========================================
# MESH EXECUTION ZONE
# ==========================================

# 1. Spawn our independent objects
my_bugatti = Car("Bugatti_Chiron")
poko_station = SmartStation("Pokhara-Cyber-Pump")

# 2. Check initial fuel of the car before the interaction
print(f"Before station visit, Bugatti fuel: {my_bugatti.fuel}%")

# 3. THE MESH: We pass the entire bugatti object INTO the station's method!
poko_station.refuel_vehicle(my_bugatti)

# 4. Check the car's fuel now!
print(f"After station visit, Bugatti fuel: {my_bugatti.fuel}%")
