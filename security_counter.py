#defining a function that checks login attempts
def check_risks(login_attempts):
	if login_attempts > 5:
		return "HIGH RISK"
	else: 
		return "LOW RISK"

#calling the function
status = check_risks(8)
print(f"Current IP status is: {status}")
