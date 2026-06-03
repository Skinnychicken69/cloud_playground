#A List containing multiple dictionaries(server in this scenario)
server_rack = [
	{"Name": "Authenticator_Server", "Status": "ONLINE", "Alerts": 0},
	{"Name": "Payment_Gateway", "Status": "OFFLINE", "Alerts": 5},
	{"Name": "Storage_Node", "Status": "ONLINE", "Alerts": 1}
]

print("SENSOR ARRAY CONNECTED. SCANNING DATA RACK...\n")

#Looping through the list where each server variable is a whole dictionary
for server in server_rack:
	if server["Status"] == "OFFLINE":
		print(f"EMERGENCY!: {server['Name']} is DOWN! -> Active Alerts: {server['Alerts']}")
	else:
		print(f"Checking Node: {server['Name']} -> Status is: {server['Status']}")

