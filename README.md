# Function Parameter and Return Value Assignment

Module 4 Topic 4 Function Parameter and Return Value Assignment

## Instructions for students

- Implement your solutions in `assignment.py`
- The tests in `test_assignment.py` can be inspected but do not modify them

### Directions - Copy/Pasted from Canvas

The area of a circle is (in words, pi times the radius squared):
~~~python
area = PI * radius**2
~~~

Write a function named get_area which takes a single radius parameter and returns the calculated area as a float.

Requirements for your function:

* Must include a docstring describing the functionality, the parameter and return type
* Must include a try/except block to handle cases when input radius is not a numeric type. If input type is invalid, function should return -1

Evaluate your function against the following radius values:

| Input | returned Value |
| ---- | ---- |
| 1 | 3.14159 |
| 5.33 | 89.24919 |
| 7.5 | 176.71458 |
| 10 | 314.15927 |
| "thirty" | -1 |