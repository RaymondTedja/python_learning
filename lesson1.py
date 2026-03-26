# 1. VARIABLES — same as JS, no let/const/var needed
name = "Raymond"
age = 25
is_learning = True          # JS: true → Python: True

# 2. STRINGS — f-strings are like JS template literals
greeting = f"Hello {name}, you are {age} years old"
print(greeting)

# 3. LISTS — same as JS arrays
skills = ["HTML", "CSS", "JavaScript"]
skills.append("Python")     # JS: skills.push("Python")
print(skills)
print(skills[0])            # HTML — indexing is same

# 4. DICTS — same as JS objects
person = {
    "name": "Raymond",
    "city": "Singapore",
    "age": 25
}
print(person["name"])       # JS: person.name or person["name"]

# 5. IF / ELSE — almost identical, just no ()  needed
if age > 18:
    print("Adult")
elif age == 18:
    print("Just turned adult")
else:
    print("Minor")

# LOOPS

# JS: for (let i = 0; i < skills.length; i++)
# Python:
skills = ["HTML", "CSS", "JavaScript", "Python"]
print(f"Loop starts:")
for skill in skills:
    print(skill)

# JS: array.forEach(skill => console.log(skill))
# Same idea, Python just reads like English

# FUNCTIONS

# JS: function add(a, b) { return a + b }
def add(a, b):
    return a + b

print(add(3, 5))


# JS: const multiply = (a, b) => a * b
# Python equivalent:
multiply = lambda a, b: a * b

print(multiply(3, 5))

numbers = [1, 2, 3, 4, 5]

def double(n):
    return n * 2

for number in numbers:
    print(double(number))

names = ["raymond", "budi", "siti", "agus"]

# Challenge 1
upper_names = [name.upper() for name in names]
print(upper_names)

# Challenge 2
long_names = [name for name in names if len(name) > 4]
print(long_names)