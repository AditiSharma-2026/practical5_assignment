# Taking input from user
numbers = input("Enter integers separated by space: ")

# Converting input string into tuple of integers
num_tuple = tuple(map(int, numbers.split()))

print("Tuple is:", num_tuple)

# a) Print total number of items
print("Total number of items:", len(num_tuple))

# b) Print last item
print("Last item in tuple:", num_tuple[-1])

# c) Print tuple in reverse order
print("Tuple in reverse order:", num_tuple[::-1])

# d) Check if integer 5 is present
if 5 in num_tuple:
    print("Yes, 5 is present in the tuple.")
else:
    print("No, 5 is not present in the tuple.")

# e) Remove first and last items, sort remaining, print result
if len(num_tuple) > 2:
    new_tuple = num_tuple[1:-1]     # remove first and last
    sorted_tuple = tuple(sorted(new_tuple))
    print("After removing first and last items and sorting:")
    print(sorted_tuple)
else:
    print("Not enough elements to remove first and last.")