from flask import Flask, render_template, request, jsonify

from quantum_move import quantum_move as build_quantum_move
from measurement import measure_move

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/quantum-move", methods=["POST"])
def quantum_move_api():

    try:
        data = request.get_json()

        cell_a = data.get("cell_a")
        cell_b = data.get("cell_b")

        # Validate input types
        if type(cell_a) is not int or type(cell_b) is not int:
            return jsonify({"error": "Cell positions must be integers"}), 400

        # Create quantum circuit
        qc = build_quantum_move(cell_a, cell_b)

        # Measure ancilla
        outcome = measure_move(qc)

        # Select cell based on measurement
        selected_cell = cell_a if outcome == 0 else cell_b

        return jsonify({
            "status": "success",
            "measurement": outcome,
            "selected_cell": selected_cell,
            "message": f"Quantum move selected cell {selected_cell + 1}"
        })

    except ValueError as error:
        return jsonify({"error": str(error)}), 400

    except Exception as error:
        app.logger.exception("Quantum move failed")
        return jsonify({"error": "Quantum operation failed"}), 500


if __name__ == "__main__":
    app.run(debug=True)