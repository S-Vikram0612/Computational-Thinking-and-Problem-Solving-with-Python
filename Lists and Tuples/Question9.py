'''
Write a function that accepts a tuple of numbers and creates two separate tuples: one containing
the elements at even positions and another containing the elements at odd positions. Return both
tuples as a nested tuple.
Sample Input: (10, 20, 30, 40, 50, 60, 70)
Expected Output: ((10, 30, 50, 70), (20, 40, 60))
'''

def split_by_position(values):
    even_positions = ()
    odd_positions = ()
    for index in range(len(values)):
            if index % 2 == 0:
                    even_positions = even_positions + (values[index],)
            else:
                    odd_positions = odd_positions + (values[index],)
    return even_positions, odd_positions
numbers = (10, 20, 30, 40, 50, 60, 70)
print(split_by_position(numbers))
