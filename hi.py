
arr = []

n = int(input("Enter number of elements: "))

for i in range(n):
    value = int(input(f"Enter element {i + 1}: "))
    arr.append(value)

print("Array:", arr)
print("Sum:", sum(arr))
print("Largest element:", max(arr))
print("Smallest element:", min(arr))
