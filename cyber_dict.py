#building a cyber profile using dictionaries
target_host = {
	"hostname": "Alpha_Core",
	"os": "Ubuntu_linux",
	"open_ports": 22,
	"risk_level": "Medium"
}

#updating existing key and adding additional one in dictionary
target_host["risk_level"]= "CRIRICAL!"
target_host["status"]= "COMPROMISED!"

#extractinfg info from dictionaries using custom label(keys)
print("--- SYSYTEM SCAN COMPLETE ---")
print(f"Target Name: {target_host['hostname']}")
print(f"Operating System: {target_host['os']}")
print(f"Risk Level: {target_host['risk_level']}")
print(f"Security Status: {target_host['status']}")
