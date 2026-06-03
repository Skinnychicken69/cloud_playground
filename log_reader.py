#opening a existing file and reading it "r"
with open("security_report.txt","r") as file:
	#pulling the data with .read() and saving it inside new variable(vault_data)
	vault_data = file.read()

print("DECRYPTING LOG FILEFROM DISK...")
print(vault_data)
