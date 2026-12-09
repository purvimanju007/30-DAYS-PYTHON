print("Hello world") #Here "Hello World" is a string(text) . A string is a series of characters .

print(4+3) #Here if you observe there is no quotation marks ("" or '') because this is a mathematical expression not text(string)
#now for example:
print("4+3") #give "4+3" as output but
print(4+3) #Gives 7 as output just like that
print("5"+"5") #gives 55 not 10






#These +,-,*,/,**,%,// are all operators

#addition(+)
print(4 + 3) 

#subtraction(-)
print(4 - 1) 

#multiplication(*)
print(3 * 4) 

#division(/)
print(5 / 2) 

#exponential(**)
print(3 ** 4)  
#here exponential operator mean 3^4 =3*3*3*3

#modulus(%) 
print(3 % 4) 
#here its a modulus operator that is the output is a reminder (3) . 
#Here, When the first number is smaller than the second number, the remainder is the first number (for non-negative integers) .
#let me give another example
print(7 % 2) #now here the reminder is 1
#if you dot understand lets say you have let me give you an example : lets think about a pizza which has 7 slices and you want to share it with 2 friends. So you give each friend 3 slices, and you keep 1 slice for yourself. That's the remainder!

#Floor division operator(//)
print(3 // 4)   
#It tells Python to divide two numbers and give the whole-number result by rounding down. 
#now to make you understand simpler , here lets take (3 // 4) as an example there are 3 chocolates and 4 people .Can you give each person one whole chocolate? No. So the answer is 0.Now lets take another example
print(7 // 2) #Now here there are 7 chocolates and 2 people. So you can give each person 3 whole chocolates and there will be 1 chocolate left. So the answer is 3.






#data types
# here type() is a function this function tells what kind of data a value is

# 1. Int
print(type(10))                  
#here 10 is an integer(whole number). example (type(100)),(type(0)),(type(-5)) all outputs are <class 'int'> only.

# 2. Float
print(type(3.14))                
#here 3.14 is a float(number that has a decimal point)

# 3. Complex
print(type(1 + 3j))              
#here 1 + 3j is a complex number. 
#Now a complex number is a number that has two parts: a real part and an imaginary part. 
#In this case, 1 is the real part and 3j is the imaginary part.

# 4. String
print(type('Purvi'))          
#here 'Purvi' is a string(text). 
#A string is a series of characters.
#It can be letters, numbers, or symbols. 
#Strings are enclosed in either single quotes (' ') or double quotes (" ").

# 5. List
print(type([1, 2, 3]))           
#here [1, 2, 3] is a list. 
#A list stores multiple values in a square bracket[].
#A list can contain different data types too: integers, floats, strings, and even other lists! example:my_list = [10, "Hello", 3.14]

# 6. Dictionary
print(type({'name': 'Purvi'}))  
#here {'name': 'Purvi'} is a dictionary. A dictionary stores key-value pairs in curly braces{}.
#Key = The name/label used to identify information.
#Value = The actual information stored under that key.
#example: {'name': 'Purvi'} has 'name' as the key and 'Purvi' as the value.like that only now
#student = {
#    "name": "Purvi",
#    "age": 21,
#    "course": "Python",
#    "city": "Bangalore"
#}
#print(student)
#Output: {'name': 'Purvi', 'age': 21, 'course': 'Python', 'city': 'Bangalore'}
#so here 'name', 'age', 'course', and 'city' are keys, and 'Purvi', 21, 'Python', and 'Bangalore' are their corresponding values.

# 7. Set
print(type({9.8, 3.14, 2.7}))
#here {9.8, 3.14, 2.7} is a set. 
#A set:
#- Uses curly brackets {}.
#- Stores unique values (no duplicates).
#- Does not maintain a guaranteed order.
#example:numbers = {1, 2, 2, 3, 3, 4} #print(numbers)
#output: {1, 2, 3, 4}

# 8. Tuple
print(type((1, 2, 3)))
#here (1, 2, 3) is a tuple. 
#A tuple is similar to a list, but it is immutable (cannot be changed).
#it uses parentheses ().
