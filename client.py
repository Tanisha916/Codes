import xmlrpc.client

# Connect to server
proxy = xmlrpc.client.ServerProxy("http://localhost:8000/")

# Take input
num = int(input("Enter a number: "))

# Call factorial function from server
result = proxy.factorial(num)

# Display result
print("Factorial is:", result)
