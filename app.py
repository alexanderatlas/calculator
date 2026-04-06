from flask import Flask, render_template, request, jsonify
from calculator.operations import calculate, CalculatorError

app = Flask(__name__)


@app.route('/')
def index():
    """Serve the calculator HTML page"""
    return render_template('index.html')


@app.route('/api/calculate', methods=['POST'])
def api_calculate():
    """
    API endpoint for calculator operations.
    
    Expected JSON request body:
    {
        "operation": "add|subtract|multiply|divide|power|sqrt|percentage",
        "operand1": float,
        "operand2": float (optional for sqrt)
    }
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No JSON data provided'}), 400
        
        operation = data.get('operation')
        operand1 = data.get('operand1')
        operand2 = data.get('operand2')
        
        # Validate inputs
        if operation is None:
            return jsonify({'error': 'Operation is required'}), 400
        
        if operand1 is None:
            return jsonify({'error': 'Operand1 is required'}), 400
        
        # Convert to float
        try:
            operand1 = float(operand1)
            if operand2 is not None:
                operand2 = float(operand2)
        except (TypeError, ValueError):
            return jsonify({'error': 'Invalid operand values'}), 400
        
        # Perform calculation
        result = calculate(operation, operand1, operand2)
        
        return jsonify({
            'success': True,
            'result': result,
            'operation': operation,
            'operand1': operand1,
            'operand2': operand2
        }), 200
    
    except CalculatorError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': f'Unexpected error: {str(e)}'}), 500


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
