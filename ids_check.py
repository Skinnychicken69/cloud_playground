#list of ip-adresses allowed 
allowed_ips = ["192.168.1.1", "192.168.1.2", "10.0.0.5"]

#banning old ip from the list
allowed_ips.remove("192.168.1.2")

#adding new ip to the list
allowed_ips.append("10.0.0.99")

for ips in allowed_ips:
	print(f"Configuring firewall rule for ip: {ips}")
