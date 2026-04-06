import math

class CalculatorError(Exception):
    """Custom exception for calculator errors"""
    pass


def add(a, b):
    """Add two numbers"""
    return a + b


def subtract(a, b):
    """Subtract b from a"""
    return a - b


def multiply(a, b):
    """Multiply two numbers"""
    return a * b


def divide(a, b):
    """Divide a by b"""
    if b == 0:
        raise CalculatorError("Cannot divide by zero")
    return a / b


def power(a, b):
    """Raise a to the power of b"""
    return a ** b


def square_root(a):
    """Calculate square root of a"""
    if a < 0:
        raise CalculatorError("Cannot calculate square root of negative number")
    return math.sqrt(a)


def percentage(a, b):
    """Calculate b percent of a"""
    if a == 0 and b < 0:
        raise CalculatorError("Invalid percentage operation")
    return (a * b) / 100


OPERATIONS = {
    'add': add,
    'subtract': subtract,
    'multiply': multiply,
    'divide': divide,
    'power': power,
    'sqrt': square_root,
    'percentage': percentage,
}


def calculate(operation, operand1, operand2=None):
    """
    Perform calculation based on operation name.
    
    Args:
        operation: Name of the operation (str)
        operand1: First operand (float)
        operand2: Second operand (float, optional for single-operand operations)
    
    Returns:
        Result of the calculation (float)
    
    Raises:
        CalculatorError: If operation is invalid or calculation fails
    """
    if operation not in OPERATIONS:
        raise CalculatorError(f"Unknown operation: {operation}")
    
    try:
        if operation == 'sqrt':
            return OPERATIONS[operation](operand1)
        else:
            if operand2 is None:
                raise CalculatorError(f"Operation {operation} requires two operands")
            return OPERATIONS[operation](operand1, operand2)
    except (TypeError, ValueError) as e:
        raise CalculatorError(f"Invalid operand values: {str(e)}")
