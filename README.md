# Quantum-Computing-Tic-tac-Toe

🎮 Quantum Tic-Tac-Toe

Quantum Tic-Tac-Toe is an interactive web-based project that combines the traditional Tic-Tac-Toe game with fundamental concepts of quantum computing.

Built using Python, Qiskit, Flask, HTML, CSS, and JavaScript, the project explores how quantum operations and measurement introduce probabilistic outcomes into gameplay.

✨ Features

- Interactive 3×3 game board for two players.
- Quantum-based move selection between two cells.
- Superposition using Hadamard gates.
- Controlled operations using CNOT gates.
- Quantum measurement to determine the selected cell.
- Winner and draw detection.
- Retro-inspired pixel-art user interface.

🛠️ Tech Stack

Technology| Purpose

Python| Core programming and game logic

Qiskit| Quantum circuit creation and execution

Flask| Backend and API integration

HTML5| Webpage structure

CSS3| Styling and pixel-art interface

JavaScript| Game interactions and frontend logic

VS Code| Development environment

Git & GitHub| Version control and project hosting

🧠 Quantum Concepts

- Superposition: Represents multiple possible quantum outcomes.
- Entanglement: Explores correlations between qubits through controlled operations.
- Measurement: Converts a quantum outcome into a classical result.
- Interference: Demonstrates how quantum probability amplitudes combine.

⚙️ How It Works

1. A player selects two empty cells.
2. The selected positions are sent to the Flask backend.
3. Qiskit constructs and executes a quantum circuit.
4. The ancilla qubit is measured.
5. Measurement outcome "0" selects the first cell, while "1" selects the second.
6. The browser updates the board with the player's symbol.

🚀 Run Locally

git clone YOUR_GITHUB_REPOSITORY_URL
cd Quantum-Tic-Tac-Toe

pip install -r requirements.txt

python app.py

Open "http://127.0.0.1:5000" in your browser.

🔮 Future Improvements

- Interactive quantum circuit visualizations.
- Animated explanations of quantum concepts.
- Persistent quantum-state management.
- Advanced quantum gameplay and cycle resolution.
- Improved learning modules for beginners.

👩‍💻 Author

Tanisha Prasad

Exploring Quantum Computing through interactive game development.

---

An educational prototype demonstrating quantum computing concepts through gameplay.
