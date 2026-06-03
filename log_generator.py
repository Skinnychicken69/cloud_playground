# Opening a physical file in Write ('w') modeinside a safe 'with' block 
with open("security_report.txt","w") as file:
	#showing data inside the file
	file.write("--- SYSTEM REPORT COMPLETED ---\n")
	file.write("Status: CLUSTER FULLYSECURED\n")
	file.write("Threat level: ZERO\n")

print("Threat report successfully burned to disk!")

