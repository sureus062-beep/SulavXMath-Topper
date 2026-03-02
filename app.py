from flask import Flask, request, jsonify, send_file
import re
import math

app = Flask(__name__)

# 🔹 WEBSITE
@app.route("/")
def home():
    return send_file("index.html")


# 🔹 METHOD 2: URL BASED
# Example: /math=10+9
@app.route("/math=<expr>")
def math_url(expr):
    return calculate(expr)


# 🔹 METHOD 1: API (used by website)
# Example: /api/math?q=10+9
@app.route("/api/math")
def math_api():
    expr = request.args.get("q")
    if not expr:
        return jsonify({"error": "No expression provided"}), 400
    return calculate(expr)


# 🔹 CORE CALCULATION FUNCTION
def calculate(expr):
    try:
        expr = expr.replace("×", "*")
        expr = expr.replace("÷", "/")
        expr = expr.replace("^", "**")

        expr = re.sub(r'√(\d+)', r'math.sqrt(\1)', expr)
        expr = re.sub(r'(\d+)%', r'(\1/100)', expr)

        # security: only math characters
        if not re.match(r'^[0-9+\-*/().mathsqrt%*]+$', expr):
            return jsonify({"error": "Invalid characters"})

        result = eval(expr, {"__builtins__": None, "math": math}, {})
        return jsonify({"answer": result})

    except:
        return jsonify({"error": "Invalid math expression"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)