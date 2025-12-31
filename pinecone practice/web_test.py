from flask import Flask, jsonify, request

app = Flask(__name__)

# Home route
@app.route("/")
def home():
    return "Hello, Flask!"

# Example API route (GET)
@app.route("/api/hello", methods=["GET"])
def hello():
    name = request.args.get("name", "world")
    return jsonify({"message": f"Hello, {name}!"})

# Example API route (POST)
@app.route("/api/echo", methods=["POST"])
def echo():
    data = request.json
    return jsonify({
        "received": data
    })

if __name__ == "__main__":
    app.run(debug=True)