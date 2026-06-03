#defining my custom macro command
def log_incident(server_name):
	print(f"Processing emergencey response for: {server_name}")
	with open("incident_log.txt","a") as file:
		file.write(f"[CRITICAL FAILURE] {server_name} went dark!\n")


#calling my custm command
log_incident("Database_core")
log_incident("Authorize_server_02")

