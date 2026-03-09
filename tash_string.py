# Base text
text1 = "sawa"
text2 = "WORD"

# 1. Case conversions
upper_text = text1.upper()        # "HELLO"
lower_text = text2.lower()        # "world"


# 2. Concatenation
concat = text1 + " " + text2      # "hello WORLD"

# 3. Merging (joining list of strings)
words = [text1, text2, "Python"]
merged = "-".join(words)          # "hello-WORLD-Python"

# 4. Slicing
full = "World"
slice1 = full[0:5]      # "hello"
slice3 = full[::-1]     # reverse: "DLROW olleh"


# 🔚 Print all results
print("🔤 String Operations Demo")
print("-" * 40)
print("Original texts:", f"'{text1}', '{text2}'")
print("Upper:", upper_text)
print("Lower:", lower_text)
print("Concatenation:", concat)
print("Merged (join):", merged)
print("Slicing [0:5]:", slice1)
print("Reverse slicing [::-1]:", slice3)
