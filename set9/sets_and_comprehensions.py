"""Week 9 practice: sets, comprehensions, and filtering.

Run: python sets_and_comprehensions.py
These are independent practice examples, not official CS50 problem solutions.
"""

names = ["Ada", "Grace", "ada", "Linus", "Grace"]

# A set keeps only unique values.
unique_names = set(names)
print("Unique names:", sorted(unique_names))

# A list comprehension transforms each item.
upper_names = [name.upper() for name in names]
print("Uppercase:", upper_names)

# A dictionary comprehension builds key-value pairs.
name_lengths = {name: len(name) for name in unique_names}
print("Name lengths:", name_lengths)

# A condition can filter a comprehension.
long_names = [name for name in unique_names if len(name) > 3]
print("Names longer than 3 characters:", sorted(long_names))
