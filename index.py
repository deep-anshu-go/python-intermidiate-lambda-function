# Lambda function ak short, one-line anonymos function hoti hai 
# Syntax: lambda arguments : expression 

# Simple Example 
add = lambda a, b: a + b
print("Sum:", add(2,4))

# Lambda with one argument
square = lambda x: x**2
print("Square of 4:", square(4))

# Lambda inside map() - apply on each element 
numbers = [1,2,3,4,5]
square = list(map(lambda n: n ** 2, numbers))
print("\nSquares using map + lambda:", square)

# Lambda insite filter() - filter even numbers
even_numbers = list(filter(lambda n: n % 2 == 0, numbers))
print("Even numbers using filter + lambda:", even_numbers)

# Lamdba with conditional logic 
max_num = lambda a,b: a if a > b else b
print("\nGreater Number:", max_num(2,5))