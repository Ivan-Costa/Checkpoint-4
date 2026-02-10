from decimal import Decimal
import math
# Exercise 1: Create a list, tuple, float, integer, decimal, and dictionary.
print('Exercise 1')
list_of_names = ['Harry', 'Ron', 'Hermione', 'Draco']
tuple_of_names = ('Gimli', 'Legolas', 'Aragorn', 'Gandalf')
num_float = 4.6
num_integer = 100
num_decimal = Decimal(5.7)
teams = {
  "RMCF": ["Courtouis", "Hujsen", "Mbappe"],
  "FCB": ["Pedri", "Yamal"],
  "ATM": ["Oblak", "Álvarez"],
}

print('--------------------')

# Exercise 2: Round your float up.
print('Exercise 2')
num_float = math.ceil(num_float)
print(num_float)
print('--------------------')

# Exercise 3: Get the square root of your float.
print('Exercise 3')
sqrt_num = math.sqrt(num_float)
print(sqrt_num)
print('--------------------')

# Exercise 4: Select the first element from your dictionary.
print('Exercise 4')
first_elem_dic = list(teams.items())[0]
print(first_elem_dic)
print('--------------------')

# Exercise 5: Select the second element from your tuple.
print('Exercise 5')
second_element_tuple = tuple_of_names[1]
print(second_element_tuple)
print('--------------------')

# Exercise 6: Add an element to the end of your list.
print('Exercise 6')
list_of_names.append('Severus')
print(list_of_names)
print('--------------------')

# Exercise 7: Replace the first element in your list.
print('Exercise 7')
list_of_names[0] = 'Dumbledore'
print(list_of_names)
print('--------------------')

# Exercise 8: Sort your list alphabetically.
print('Exercise 8')
list_of_names.sort()
print(list_of_names)
print('--------------------')

# Exercise 9: Use reassignment to add an element to your tuple.
print('Exercise 9')
tuple_of_names += ('Saruman',)
print(tuple_of_names)
print('--------------------')