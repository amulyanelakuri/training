pin = "1234"

attempt = 0
while attempt < 3:
	entered_pin = input("Enter PIN: ")
	if entered_pin == pin:
		print("Success")
		break
	attempt += 1
else:
	print("PIN is blocked")
