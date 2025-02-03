import pytest
import ast
import importlib
from unittest.mock import patch

# Test to check for file docstring
def test_file_docstring():
    with open('assignment.py', 'r') as file:
        tree = ast.parse(file.read())
    docstring = ast.get_docstring(tree)
    assert docstring is not None, "DMACC Student, there does not appear to be a docstring at the top of your file. Please add a docstring explaining what your code does."

# Test to check for the function 'get_area'
def test_get_area_function():
    with open('assignment.py', 'r') as file:
        tree = ast.parse(file.read())
    function_def = any(isinstance(node, ast.FunctionDef) and node.name == 'get_area' for node in ast.walk(tree))
    assert function_def, "DMACC Student, there does not appear to be a function named 'get_area' in your code. Please create a function named 'get_area'."

# Test to check if 'get_area' function has a reST style docstring
def test_get_area_function_docstring():
    with open('assignment.py', 'r') as file:
        tree = ast.parse(file.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == 'get_area':
            docstring = ast.get_docstring(node)
            assert docstring is not None, "DMACC Student, the function 'get_area' does not have a docstring. Please add a reST style docstring to the function."
            assert ":param" in docstring and ":returns:" in docstring, "DMACC Student, the function 'get_area' docstring does not follow the reST style guide. Please ensure it includes ':param' and ':returns:'."

# Test to check the return value of 'get_area' function
def test_get_area_return_value():
    from assignment import get_area
    test_cases = [
        (1, 3.14159),
        (5.33, 89.24919),
        (7.5, 176.71458),
        (10, 314.15927),
        ("thirty", -1)
    ]
    for radius, expected in test_cases:
        if isinstance(radius, (int, float)):
            result = get_area(radius)
            assert result == pytest.approx(expected, rel=1e-5), f"DMACC Student, the function 'get_area' did not return the expected value for input {radius}. Expected {expected}, but got {result}.\nPotentially check your value of PI is enough digits, or that your function is correct."
        else:
            result = get_area(radius)
            assert result == expected, f"DMACC Student, the function 'get_area' did not return the expected value for input {radius}. Expected {expected}, but got {result}.\nPotentially check your value of PI is enough digits, or that your function is correct."

if __name__ == "__main__":
    pytest.main()