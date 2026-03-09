# element of three
mark =["Ms/Mr", "Mrs", "Miss"]
print(mark)
print(" ")

print("\n🔹 1D LIST DEMO")
arr1 = [10, 30, 60, 70,100]
print("Original list:", arr1)
print(" ")

# ➕ Insert / Add
arr1.append(40)          # add 40 at end → [10, 20, 30, 40]
arr1.insert(1, 15)       # insert 15 at index 1 → [10, 15, 20, 30, 40]
print("After append(40) & insert(1,15):", arr1)
print(" ")

# ➖ Delete / Remove
arr1.remove(15)          # removes first 15 → [10, 20, 30, 40]
popped = arr1.pop()      # removes & returns last (40) → [10, 20, 30]
print("After remove(15) & pop():", arr1, "| Popped value:", popped)
print(" ")

# 🔗 Merge (concatenate)
arr2 = [50, 60]
merged = arr1 + arr2     # [10, 20, 30, 50, 60]
print("Merged (arr1 + arr2):", merged)
print(" ")

#reverse
g= list(reversed("Martha"))
print(g)

# sort
k = sorted("Martha")
print(k)

