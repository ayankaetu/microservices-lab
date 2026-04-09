from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/orders')
def get_orders():
    return jsonify(["Microservice1", "Microservice2"])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)