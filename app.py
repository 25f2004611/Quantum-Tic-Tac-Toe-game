from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/quantum-move", methods=["POST"])
def quantum_move_api():

    data = request.get_json()

    cell_a = data.get("cell_a")
    cell_b = data.get("cell_b")

    if not isinstance(cell_a, int) or not isinstance(cell_b, int):
        return jsonify({"error": "Cell positions must be integers"}), 400

    if not (0 <= cell_a <= 8 and 0 <= cell_b <= 8):
        return jsonify({"error": "Invalid cell position"}), 400

    if cell_a == cell_b:
        return jsonify({"error": "Choose two different cells"}), 400

    return jsonify({
        "status": "success",
        "message": "Quantum move request received!",
        "cell_a": cell_a,
        "cell_b": cell_b
    })


if __name__ == "__main__":
    app.run(debug=True)