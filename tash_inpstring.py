# Base text - Now getting values from user input

text1 = input(" 1- ")
text2 = input(" 2- ")
full = input(" 3- ")

# 1. Case conversions
upper_text = text1.upper()
lower_text = text2.lower()

# 2. Concatenation
concat = text1 + " " + text2

# 3. Merging (joining list of strings)
words = [text1, text2, input(" 4- ")]
merged = "-".join(words)

# 4. Slicing
# We use the string 'full' which was also taken as input
slice1 = full[0:5]
slice3 = full[::-1] # reverse



# 🔚 Print all results
print("\n" + "=" * 50)
print("🔤 String Operations Demo Results")
print("=" * 50)
print("Original texts:", f"'{text1}', '{text2}'")
print("-" * 40)
print("Upper:", upper_text)
print("Lower:", lower_text)
print("Concatenation:", concat)
print("Merged (join):", merged)
print("Length ", len(merged))
print("-" * 40)
print("Slicing [0:5]:", slice1)
print("Reverse slicing [::-1]:", slice3)
print("=" * 50)