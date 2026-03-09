# Get the upper limit for the loops from the user
limit = int(input("Enter an integer for the upper limit: "))

print("for")
# Use the user-defined limit in the range function (range goes up to, but does not include, the limit)
for i in range(1, limit + 1):
    print(i +2)

print(" ")

# while version
print("while")
i = 1
while i <= limit:
    print(i)
    i += 2
