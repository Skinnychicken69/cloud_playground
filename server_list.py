#this is list of servers
servers = ["Firewall", "Database", "Web_server","Backup_cloud"]

#adding a new server in the list
servers.append("Mainframe")

#removing an old server from the list
servers.remove("Database")

for s in servers:
	print(f"Scanning security protocols on: {s}") 
