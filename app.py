print("=====================================")
print("       Cloud Playground Active       ")
print("=====================================")

name = input("Enter your username:")
print(f"welcome to the grid, {name}!")

#this is my cloud servers info ig
servers = 5
containers_per_servers = 4
total_containers = servers + containers_per_servers
print(f"The cloud infrastructure is running {total_containers} total containers curently.")

#created a firewall for my cloud server
print("\n[SYSTEM] Running security check...")

if name == "Sudatta":
	print("ACCESS GRANTED. Welcome Admin")
	print("Cloud systems are running at 100% efficiency.")
else:
	print("ACCESS DENIED! Unknown user detected.")
	print("SECURITY PROTOCOLS ENGAGED! ALERTING ADMIN")

