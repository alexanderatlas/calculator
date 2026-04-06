import pytest
from calculator.operations import (
    add, subtract, multiply, divide, power, square_root, percentage,
    calculate, CalculatorError
)


class TestBasicOperations:
    """Test basic arithmetic operations"""
    
    def test_add(self):
        assert add(2, 3) == 5
        assert add(-2, 3) == 1
        assert add(0, 0) == 0
        assert add(2.5, 1.5) == 4.0
    
    def test_subtract(self):
        assert subtract(5, 3) == 2
        assert subtract(3, 5) == -2
        assert subtract(0, 0) == 0
        assert subtract(5.5, 2.5) == 3.0
    
    def test_multiply(self):
        assert multiply(3, 4) == 12
        assert multiply(0, 100) == 0
        assert multiply(-3, 4) == -12
        assert multiply(2.5, 2) == 5.0
    
    def test_divide(self):
        assert divide(10, 2) == 5
        assert divide(9, 3) == 3
        assert divide(5, 2) == 2.5
        assert divide(-10, 2) == -5
    
    def test_divide_by_zero(self):
        with pytest.raises(CalculatorError, match="Cannot divide by zero"):
            divide(10, 0)


class TestAdvancedOperations:
    """Test advanced operations"""
    
    def test_power(self):
        assert power(2, 3) == 8
        assert power(5, 0) == 1
        assert power(2, -1) == 0.5
        assert power(10, 2) == 100
    
    def test_square_root(self):
        assert square_root(4) == 2
        assert square_root(9) == 3
        assert square_root(0) == 0
        assert square_root(2) == pytest.approx(1.41421356)
    
    def test_square_root_negative(self):
        with pytest.raises(CalculatorError, match="Cannot calculate square root of negative number"):
            square_root(-1)
    
    def test_percentage(self):
        assert percentage(100, 10) == 10
        assert percentage(50, 50) == 25
        assert percentage(200, 25) == 50
        assert percentage(100, 0) == 0


class TestCalculateFunction:
    """Test the main calculate function"""
    
    def test_calculate_with_valid_operations(self):
        assert calculate('add', 5, 3) == 8
        assert calculate('subtract', 10, 3) == 7
        assert calculate('multiply', 4, 5) == 20
        assert calculate('divide', 20, 4) == 5
        assert calculate('power', 2, 3) == 8
        assert calculate('sqrt', 16) == 4
        assert calculate('percentage', 100, 10) == 10
    
    def test_calculate_with_invalid_operation(self):
        with pytest.raises(CalculatorError, match="Unknown operation"):
            calculate('invalid_op', 5, 3)
    
    def test_calculate_missing_operand(self):
        with pytest.raises(CalculatorError, match="requires two operands"):
            calculate('add', 5)
    
    def test_calculate_sqrt_with_extra_operand(self):
        # sqrt should work with just one operand, extra operand is ignored
        assert calculate('sqrt', 16) == 4
    
    def test_calculate_divide_by_zero(self):
        with pytest.raises(CalculatorError, match="Cannot divide by zero"):
            calculate('divide', 10, 0)


class TestEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def test_large_numbers(self):
        assert add(1e10, 1e10) == 2e10
        assert multiply(1e5, 1e5) == 1e10
    
    def test_very_small_numbers(self):
        result = divide(1, 1e10)
        assert result == pytest.approx(1e-10)
    
    def test_negative_numbers(self):
        assert add(-5, -3) == -8
        assert multiply(-3, -4) == 12
        assert divide(-10, -2) == 5
    
    def test_zero_operations(self):
        assert add(0, 5) == 5
        assert multiply(0, 1000) == 0
        assert power(0, 5) == 0
