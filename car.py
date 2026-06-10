class car:
	#Defining car traits
	def __init__(self, model_name):
		self.model = model_name
		self.feul = 100	#all car has 100l of feul capacity
		self.status = "Parked"

	#defining car an action
	def car_drive(self):
		self.status = "Running"
		self.feul = self.feul-30
		print(f"{self.model} is currently running smoothly!. {self.feul}l of feul is still in the tank.")

#=================================
#        TESTING ZONE
#=================================

#selecting a car
my_car = car("Bugatti_Chiron")

#status of the car
print(f"Initial Status: {my_car.status}")

#executing car's action
my_car.car_drive()
