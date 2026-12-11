# Task 1
# ------
# Write a python program:
# -> read a port number from <STDIN>
# -> Test input port number range is 5001-5999
#               -> initialize app name is CRM
#    |__ initialize app name is demoApp
port_number = int(input("Enter a port number: "))

if 5001 <= port_number <= 5999:
	app_name = "CRM"
else:
	app_name = "demoApp"

print("App name:", app_name)
print("Port number:", port_number)


