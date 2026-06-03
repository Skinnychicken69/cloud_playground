#designing the blueprint that RETURNS data
def calculate_tax(price):
	tax_amount = price * 0.05
	return tax_amount

#calling the function
final_tax = calculate_tax(200)
print (f"total tax calculated: ${final_tax}")
