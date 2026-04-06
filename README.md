# Python Calculator Application

A web-based calculator application built with Flask and Python.

## Features

- **Basic Operations**: Addition, Subtraction, Multiplication, Division
- **Advanced Operations**: Power, Square Root, Percentage
- **Error Handling**: Handles division by zero, negative square roots, invalid inputs
- **Responsive UI**: Clean, modern interface that works on desktop and mobile
- **Comprehensive Tests**: Full test coverage with pytest

## Project Structure

```
calculator/
├── app.py                    # Flask application
├── calculator/
│   ├── __init__.py
│   └── operations.py         # Calculator logic
├── templates/
│   └── index.html            # Web interface
├── static/
│   └── style.css             # Styling
├── tests/
│   ├── __init__.py
│   └── test_operations.py    # Unit tests
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## Installation

1. Clone or download the project
2. Navigate to the project directory:
   ```bash
   cd calculator
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. Start the Flask development server:
   ```bash
   python app.py
   ```
2. Open your web browser and go to: `http://127.0.0.1:5000`
3. Use the calculator interface to perform calculations

## Running Tests

Run all tests with pytest:
```bash
pytest tests/ -v
```

Run with coverage:
```bash
pytest tests/ -v --cov=calculator
```

## Supported Operations

### Basic Operations
- **Add** (+): Adds two numbers
- **Subtract** (-): Subtracts the second number from the first
- **Multiply** (*): Multiplies two numbers
- **Divide** (/): Divides the first number by the second

### Advanced Operations
- **Power** (x^y): Raises the first number to the power of the second
- **Square Root** (√): Calculates the square root of a number
- **Percentage** (%): Calculates the percentage of a number

## API Endpoints

### POST /api/calculate
Performs a calculation operation.

**Request Body:**
```json
{
    "operation": "add|subtract|multiply|divide|power|sqrt|percentage",
    "operand1": 10,
    "operand2": 5
}
```

**Response (Success):**
```json
{
    "success": true,
    "result": 15,
    "operation": "add",
    "operand1": 10,
    "operand2": 5
}
```

**Response (Error):**
```json
{
    "error": "Cannot divide by zero"
}
```

## Error Handling

- Division by zero: Returns error message
- Negative square root: Returns error message
- Invalid operations: Returns error message
- Invalid operand values: Returns error message

## Technologies Used

- **Backend**: Python, Flask
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Testing**: pytest
- **Math**: Python's math library for advanced operations

## License

This project is open source and available for educational purposes.
