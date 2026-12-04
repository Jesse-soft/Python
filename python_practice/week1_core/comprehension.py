square_even_numbers = []
for n in range(21):
    if n % 2 == 0:
      square_even_numbers.append(n ** 2)

print(square_even_numbers)

square_even_numbers = [n**2 for n in range(21) if n % 2 == 0]
squares_odd_numbers = [n**2 for n in range(21) if n % 2 != 0]
print(squares_odd_numbers)

squares_dict = {}
for i, n in enumerate(range(21)):
   if n % 2 == 0:
      squares_dict[i]= n**2

print(squares_dict)
squares_dict = {i: n**2 for i, n in enumerate(range(21)) if n % 2 == 0}

squares_set = set()
for n in range(21):
    if n % 2 == 0:
      squares_set.add(n ** 2)

print(squares_set)
squares_set = {n**2 for n in range(21) if n % 2 == 0}

num_squares = {i: n for i, n in enumerate(sorted(square_even_numbers + squares_odd_numbers))}
print(num_squares)

