# Forward iteration
print("Forward iteration")
my_list = ['10', '30', '60', '40']
for item in my_list:
    print(item)
print(" ")

print("Backward iteration")
s = "Background"

# iterate backward
for i in range(len(s) - 1, -1, -1):
    print(s[i])
