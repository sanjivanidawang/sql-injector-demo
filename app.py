from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('login.html')

@app.route('/search', methods=['POST'])
def search():
    name = request.form['name']

    # Vulnerable SQL Injection demo logic (no real DB needed for cloud demo simplicity)
    data = [
        (1, "Laptop", 50000),
        (2, "Phone", 20000),
        (3, "Tablet", 30000)
    ]

    # Simulated SQL injection behavior
    if name.strip() == "' OR '1'='1":
        return str(data)

    result = [item for item in data if name.lower() in item[1].lower()]
    return str(result)

if __name__ == "__main__":
    app.run()
