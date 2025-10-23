from flask import Flask, request, jsonify
import calculator  # তোমার calculator.py ইমপোর্ট করছি

app = Flask(__name__)

@app.route('/')
def home():
    return "🧮 Welcome to Simple Calculator API! Use POST /calculate with JSON data."

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        data = request.get_json()
        a = float(data.get('a'))
        b = float(data.get('b'))
        op = data.get('operation')

        if op == '+':
            result = calculator.add(a, b)
        elif op == '-':
            result = calculator.subtract(a, b)
        elif op == '*':
            result = calculator.multiply(a, b)
        elif op == '/':
            result = calculator.divide(a, b)
        else:
            return jsonify({"error": "Invalid operation! Use +, -, *, or /"}), 400

        return jsonify({
            "operation": op,
            "a": a,
            "b": b,
            "result": result
        })
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": "Invalid input format!"}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
