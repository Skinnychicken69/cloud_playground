#Using 'a' mode to add new data in existing file
with open("security_report.txt","a") as file:
	file.write("Incident Log: Intrusion attempt blocked on Port 22\n")

print("New incident added to the bottom of the log file!")
