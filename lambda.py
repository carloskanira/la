add=lambda a,b:a+b
subtract=lambda a,b:a-b
multiply=lambda a,b:a*b
divide=lambda a,b:a/b if b!=0 else 'Error: Division by zero'

print(add(5, 3))      
print(subtract(5, 3))   
print(multiply(5, 3))   
print(divide(5, 3))     
print(divide(5, 0))     
