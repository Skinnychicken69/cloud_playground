x#list of dictionaries with networks name and network's satus
system_list = [
	{"name": "main_room_network", "status": "safe"},
	{"name": "server_room_network", "status": "safe"},
	{"name": "admin_room_network", "status": "critical"}
 ]

print("CONNECTED TO SERVERS. CHECKING NETWORK STATUS...\n")

#defining a function that loops through system_list and appends a warning line in existing file
def scan_network(systems):
	for system in systems:
		if system["status"] == "critical":
			with open("network_alerts.txt","a") as file:
				file.write(f"[ALERT] {system['name']} requires immediate attention!\n")
#calling the function 
scan_network(system_list)
