def square_range(start, end, numbers):
    squared = []
    for i in range(len(numbers)):
        if start <= i <= end:
            squared.append(numbers[i] ** 2)
        else:
            squared.append(numbers[i])
    return squared

# Example usage
my_list = [1, 2, 3, 4, 5, 6, 7]
start_index = 2
end_index = 5

result = square_range(start_index, end_index, my_list)
print("Original list:", my_list)
print("Modified list:", result)
