# Q1
def multiply_numbers(a, b):
    """Return the product of two numbers."""
    return a * b


result = multiply_numbers(5, 10)
print(result)


# Q2
def calculate_total_price(price, tax_rate=0.05):
    # Add tax to base price
    return price * (1 + tax_rate)


total_default = calculate_total_price(100.0)
total_custom = calculate_total_price(100.0, 0.10)

print("Default tax total:", total_default)
print("Custom tax total:", total_custom)


# Q3
prices = [10.0, 25.0, 50.0, 100.0]
# Apply 10% discount
discounted = list(map(lambda p: p * 0.9, prices))
print(discounted)


# Q4
scores = [45, 62, 78, 55, 90, 38, 81]
# Filter passing scores
passing = list(filter(lambda s: s >= 60, scores))
print(passing)


# Q5
from collections import Counter

responses = ["Python", "Java", "Python", "C++", "Python", "Java"]
counts = Counter(responses)
print(dict(counts))


# Q6
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Cannot divide by zero.")
        return None


print(safe_divide(10, 2))
print(safe_divide(10, 0))


# Q7
def generate_numbers(limit):
    for i in range(1, limit + 1):
        yield i


for num in generate_numbers(5):
    print(num)


# Q8
class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def has_passed(self):
        return self.score >= 50


student = Student("Alex", 72)
print("Passed:", student.has_passed())


# Q9
class Student:
    def __init__(self, name, score):
        self.name = name
        self._score = 0
        self.set_score(score)

    def set_score(self, new_score):
        # Validate score range
        if 0 <= new_score <= 100:
            self._score = new_score
        else:
            print("Invalid score. Must be between 0 and 100.")

    def has_passed(self):
        return self._score >= 50


student = Student("Alex", 80)
student.set_score(150)
print("Passed:", student.has_passed())


# Q10
def read_text_file(filepath):
    try:
        with open(filepath, "r") as file:
            return file.read()
    except FileNotFoundError:
        print("File not found. Please check the filepath.")


read_text_file("missing_data.txt")


# Q11
# Dictionary operations
product = {"name": "Laptop", "price": 1200.0, "stock": 15}
product["price"] = 1100.0
product["category"] = "Electronics"
print(product.keys())

# List operations
scores = [75, 82, 90, 68, 95]
scores.append(88)
scores.remove(68)
print(scores)
print(len(scores))