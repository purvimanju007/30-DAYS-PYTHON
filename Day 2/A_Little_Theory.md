# 🐍 30 Days of Python — Day 02

<div align="center">

# ✨ DAY 02: Python Fundamentals

### Variables • Built-in Functions • Data Types

![Python](https://img.shields.io/badge/Python-Beginner-blue?style=for-the-badge&logo=python&logoColor=white)
![Day](https://img.shields.io/badge/Day-02%2F30-orange?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

**Welcome to Day 2 of my Python learning journey!**

Today, we are learning three important Python concepts that form the foundation of almost every Python program.

</div>

---

## 📌 Today's Learning Goals

By the end of Day 2, I should understand:

- [x] What built-in functions are.
- [x] How variables work.
- [x] Different data types in Python.
- [x] How to identify data types using `type()`.
- [x] How to convert one data type into another.

---

# 1. Built-in Functions

### What are built-in functions?

Built-in functions are functions that Python already provides.

Think of them as ready-made tools. Instead of writing everything from scratch, we can directly use these functions in our programs.

For example:

```python
print("Hello, World!")
```

**Output:**
```text
Hello, World!
```

Here, `print()` is a built-in function that displays something on the screen.

### Some commonly used built-in functions

| Function | What does it do? |
|---|---|
| `print()` | Displays output |
| `input()` | Takes input from the user |
| `type()` | Checks the data type |
| `len()` | Finds the length |
| `int()` | Converts a value into an integer |
| `float()` | Converts a value into a decimal number |
| `str()` | Converts a value into a string |
| `list()` | Creates a list |
| `dict()` | Creates a dictionary |
| `filter()` | Filters items based on a condition |
| `open()` | Opens a file |
| `help()` | Shows information about something |
| `dir()` | Shows available attributes and methods |

### Let's understand them with examples!

**1. `print()` — Display something**

```python
print("I am learning Python")
print(100)
```

Output:
```text
I am learning Python
100
```

**2. `type()` — Check the data type**

```python
print(type(25))
print(type("Python"))
```

Output:
```text
<class 'int'>
<class 'str'>
```

**3. `len()` — Count the number of items**

```python
name = "Python"
print(len(name))
```

Output:
```text
6
```

**4. `input()` — Take information from the user**

```python
name = input("Enter your name: ")
print("Hello", name)
```

Example output:
```text
Enter your name: Ammu
Hello Ammu
```

Remember: `input()` gives us a string by default, even if the user enters a number.

**5. `int()`, `float()` and `str()` — Convert data types**

```python
age = "21"

print(int(age))
print(float(age))
print(str(100))
```

Output:
```text
21
21.0
100
```

**6. `list()` — Create a list**

```python
numbers = list((10, 20, 30))
print(numbers)
```

Output:
```text
[10, 20, 30]
```

**7. `dict()` — Create a dictionary**

```python
student = dict(name="Ammu", age=21)
print(student)
```

Output:
```text
{'name': 'Ammu', 'age': 21}
```

**8. `filter()` — Select items that match a condition**

```python
numbers = [1, 2, 3, 4, 5, 6]

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

print(even_numbers)
```

Output:
```text
[2, 4, 6]
```

Here, `filter()` selects only the even numbers.

**9. `open()` — Work with files**

```python
with open("demo.txt", "w") as file:
    file.write("Hello Python!")
```

This creates a file called `demo.txt` and writes text into it.

**10. `help()` — Get information**

```python
help(len)
```

This displays information about the `len()` function.

**11. `dir()` — Explore available methods and attributes**

```python
name = "python"
print(dir(name))
```

This displays the methods and attributes available for a string.

> 💡 **Remember:** You don't need to memorise every built-in function today. Understand what they do and practise using them.

---

# 2. 📦 Variables

### What is a variable?

A variable is a name used to store or refer to a value in a program.

Think of a variable as a labelled box.

For example:

```python
name = "Ammu"
age = 21
```

Here:

- `name` is a variable.
- `"Ammu"` is its value.
- `age` is another variable.
- `21` is its value.

We use the `=` symbol to assign a value to a variable.

### Creating variables

```python
first_name = "Ammu"
last_name = "Manju"
age = 21
country = "India"

print(first_name)
print(last_name)
print(age)
print(country)
```

Output:
```text
Ammu
Manju
21
India
```

### Rules for naming variables

Python has some rules when creating variable names.

| Rule | Example |
|---|---|
| A variable name can contain letters | `name` |
| It can contain numbers, but cannot start with a number | `age2` |
| Underscores are allowed | `first_name` |
| Spaces are not allowed | `first name` ❌ |
| Special characters like `@` and `-` are not allowed | `user@name` ❌ |
| Variable names are case-sensitive | `age` and `Age` are different |

### Valid and invalid variable names

```python
# Valid variable names
name = "Ammu"
age = 21
student_id = 101
myAge = 20

# Invalid variable names
# 2name = "Ammu"
# first-name = "Ammu"
# first name = "Ammu"
```

### Python naming style: snake_case

Python programmers commonly use **snake_case** for variable names.

It means writing words in lowercase and separating them using underscores.

```python
first_name = "Ammu"
last_name = "Manju"
student_age = 21
```

### Updating a variable

We can change the value of a variable whenever needed.

```python
age = 20
print(age)

age = 21
print(age)
```

Output:
```text
20
21
```

The value of `age` changed from 20 to 21.

### Using variables in calculations

```python
a = 10
b = 5

print(a + b)
print(a - b)
print(a * b)
print(a / b)
```

Output:
```text
15
5
50
2.0
```

### Assigning multiple variables

Python also allows us to assign values to multiple variables in one line.

```python
name, age, country = "Ammu", 21, "India"

print(name)
print(age)
print(country)
```

Output:
```text
Ammu
21
India
```

> 💡 **Remember:** Choose meaningful variable names. `student_age` is easier to understand than `x`.

---

# 3. 🧩 Data Types

### What are data types?

A data type tells Python what kind of value we are working with.

For example:

- `25` is a number.
- `"Hello"` is text.
- `True` is a Boolean value.

Python has different data types for storing different kinds of information.

### Main Python data types

| Data Type | Meaning | Example |
|---|---|---|
| `int` | Whole numbers | `25` |
| `float` | Decimal numbers | `3.14` |
| `complex` | Complex numbers | `2 + 3j` |
| `str` | Text | `"Python"` |
| `bool` | True or False | `True` |
| `list` | Ordered, changeable collection | `[1, 2, 3]` |
| `tuple` | Ordered, unchangeable collection | `(1, 2, 3)` |
| `set` | Collection of unique values | `{1, 2, 3}` |
| `dict` | Key-value pairs | `{"name": "Ammu"}` |
| `NoneType` | Represents no value | `None` |

### Let's understand each data type!

**1. Integer (`int`)**

Stores whole numbers without decimal points.

```python
age = 21
marks = 95

print(age)
print(type(age))
```

Output:
```text
21
<class 'int'>
```

**2. Float (`float`)**

Stores numbers with decimal points.

```python
height = 5.4
price = 99.50

print(height)
print(type(height))
```

Output:
```text
5.4
<class 'float'>
```

**3. Complex (`complex`)**

Stores complex numbers using `j` to represent the imaginary part.

```python
number = 2 + 3j

print(number)
print(type(number))
```

Output:
```text
(2+3j)
<class 'complex'>
```

**4. String (`str`)**

Stores text. Strings are written inside single or double quotation marks.

```python
name = "Python"
language = 'Programming'

print(name)
print(type(name))
```

Output:
```text
Python
<class 'str'>
```

**5. Boolean (`bool`)**

Stores only two possible values: `True` or `False`.

```python
is_student = True
is_working = False

print(is_student)
print(type(is_student))
```

Output:
```text
True
<class 'bool'>
```

**6. List (`list`)**

A list stores multiple values inside square brackets `[]`.

Lists are ordered and can be changed.

```python
fruits = ["apple", "banana", "mango"]

print(fruits)
print(type(fruits))
```

Output:
```text
['apple', 'banana', 'mango']
<class 'list'>
```

**7. Tuple (`tuple`)**

A tuple stores multiple values inside parentheses `()`.

Unlike lists, tuples cannot be changed after creation.

```python
numbers = (10, 20, 30)

print(numbers)
print(type(numbers))
```

Output:
```text
(10, 20, 30)
<class 'tuple'>
```

**8. Set (`set`)**

A set stores unique values. Duplicate values are automatically removed.

```python
numbers = {1, 2, 2, 3, 4}

print(numbers)
print(type(numbers))
```

Possible output:
```text
{1, 2, 3, 4}
<class 'set'>
```

**9. Dictionary (`dict`)**

A dictionary stores information in key-value pairs.

```python
student = {
    "name": "Ammu",
    "age": 21,
    "branch": "AIML"
}

print(student)
print(type(student))
```

Output:
```text
{'name': 'Ammu', 'age': 21, 'branch': 'AIML'}
<class 'dict'>
```

We can access a value using its key:

```python
print(student["name"])
```

Output:
```text
Ammu
```

**10. None (`NoneType`)**

`None` represents the absence of a value.

```python
result = None

print(result)
print(type(result))
```

Output:
```text
None
<class 'NoneType'>
```

---

## 🔍 How to Check the Data Type?

We use the `type()` function to find out the data type of a value.

```python
print(type(10))
print(type(3.14))
print(type(1 + 3j))
print(type("Python"))
print(type(True))
print(type([1, 2, 3]))
print(type((1, 2, 3)))
print(type({1, 2, 3}))
print(type({"name": "Ammu"}))
print(type(None))
```

Output:
```text
<class 'int'>
<class 'float'>
<class 'complex'>
<class 'str'>
<class 'bool'>
<class 'list'>
<class 'tuple'>
<class 'set'>
<class 'dict'>
<class 'NoneType'>
```

### ⚡ Quick Comparison: List vs Tuple vs Set vs Dictionary

| Collection | Brackets | Main feature |
|---|---|---|
| List | `[]` | Ordered and changeable |
| Tuple | `()` | Ordered and unchangeable |
| Set | `{}` | Unique values |
| Dictionary | `{key: value}` | Key-value pairs |

**Important:** An empty `{}` creates a dictionary, not a set.

To create an empty set, use:

```python
my_set = set()
```

---

# 4. 🔄 Type Conversion

### What is type conversion?

Type conversion means changing a value from one data type to another.

For example, converting a string into an integer.

```python
age = "21"

age = int(age)

print(age)
print(type(age))
```

Output:
```text
21
<class 'int'>
```

### Common conversion functions

| Function | Conversion |
|---|---|
| `int()` | Converts to integer |
| `float()` | Converts to float |
| `str()` | Converts to string |
| `list()` | Converts to list |
| `tuple()` | Converts to tuple |
| `set()` | Converts to set |
| `dict()` | Creates a dictionary from suitable key-value data |

### Example

```python
number = 10

print(float(number))
print(str(number))
```

Output:
```text
10.0
10
```

> ⚠️ **Common mistake:** `int("hello")` will produce a `ValueError` because `"hello"` cannot be converted into an integer.

---

# 5. 💻 Day 2 Practice

Now let's use what we learned!

### Program 1: Display personal information

```python
name = "Ammu"
age = 21
country = "India"

print("Name:", name)
print("Age:", age)
print("Country:", country)
```

### Program 2: Check data types

```python
a = 100
b = 10.5
c = "Python"
d = True

print(type(a))
print(type(b))
print(type(c))
print(type(d))
```

### Program 3: Take user input

```python
name = input("Enter your name: ")
age = int(input("Enter your age: "))

print("Hello", name)
print("Your age is", age)
```

### Program 4: Simple calculator

```python
num1 = 20
num2 = 10

print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)
print("Division:", num1 / num2)
```

### Program 5: Convert data types

```python
number = "100"

integer_number = int(number)
float_number = float(number)

print(integer_number)
print(float_number)
print(type(integer_number))
print(type(float_number))
```

---

# 🎯 Day 2 Mini Challenge

Try solving these without looking at the examples above!

1. Create variables for your name, age, college and branch.
2. Print all the variables.
3. Create a list containing five favourite foods.
4. Create a dictionary containing your name, age and city.
5. Check the data type of `100`, `10.5`, `"Hello"` and `False`.
6. Take two numbers from the user and print their sum.
7. Convert `"50"` into an integer and a float.

<details>
<summary>💡 Click to see the challenge answers</summary>

**1. Create variables**

```python
name = "Ammu"
age = 21
college = "Dayananda Sagar University"
branch = "AIML"
```

**2. Print the variables**

```python
print(name, age, college, branch)
```

**3. Create a list**

```python
foods = ["Dosa", "Idli", "Pizza", "Pasta", "Biryani"]
print(foods)
```

**4. Create a dictionary**

```python
student = {
    "name": "Ammu",
    "age": 21,
    "city": "Bangalore"
}

print(student)
```

**5. Check data types**

```python
print(type(100))
print(type(10.5))
print(type("Hello"))
print(type(False))
```

**6. Add two user-input numbers**

```python
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Sum:", a + b)
```

**7. Convert `"50"`**

```python
number = "50"

print(int(number))
print(float(number))
```

</details>

---

# 📝 Day 2 Summary

Today I learned:

- Built-in functions are ready-made functions provided by Python.
- Variables are names used to store or refer to values.
- Data types tell Python what kind of data we are working with.
- `type()` helps us identify data types.
- Type conversion changes one data type into another.
- Python has different collection types such as lists, tuples, sets and dictionaries.

<details>
<summary>📚 Important concepts to remember</summary>

| Concept | Remember |
|---|---|
| `print()` | Displays output |
| `input()` | Takes user input |
| `type()` | Checks data type |
| `len()` | Counts items |
| `=` | Assigns a value |
| `int()` | Converts to integer |
| `float()` | Converts to decimal |
| `str()` | Converts to string |

</details>

---

<div align="center">

## 🎉 DAY 02 COMPLETED!

**Small steps every day lead to big results.**

🐍 One more day closer to becoming confident in Python!

### ⏭️ Coming Up: Day 03

More Python concepts, more practice and more coding!

</div>

---

**My learning approach:** Understand the concept → Write the code → Check the output → Practise independently.

