from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    expression = request.json['expression']

    try:
        result = eval(expression)
        return jsonify({"result": result})
    except:
        return jsonify({"result": "Ошибка"})

if __name__ == '__main__':
    app.run(debug=True)