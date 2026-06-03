#server database
firewall_rules = {
	"Port 22": "BLOCKED",
	"Port 23": "ALLOWED",
	"Port 24": "ALLOWED",
	"Port 25": "BLOCKED"
}

firewall_rules["Port 26"] = "SUSPICIOUS"
print("FORWARDING LIVE FIREWALL LOGS...")

#looping through both keys and values using .items
for port, status in firewall_rules.items():
	if status == "BLOCKED":
		print(f"Security Alert!: {port} is a THREAT!")
	elif status == "SUSPICIOUS":
		print(f"Warning!: {port} requires a Inspection!")
