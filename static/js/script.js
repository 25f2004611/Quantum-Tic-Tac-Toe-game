const cells = document.querySelectorAll(".cell");
const statusText = document.getElementById("status");
const resetButton = document.getElementById("reset-button");

let board = Array(9).fill(null);
let currentPlayer = "X";
let selectedCells = [];
let isProcessing = false;

const winningCombinations = [
    [0, 1, 2], [3, 4, 5],
    [6, 7, 8], [0, 3, 6],
    [1, 4, 7], [2, 5, 8],
    [0, 4, 8], [2, 4, 6]
];

function checkWinner() {
    return winningCombinations.some(([a, b, c]) =>
        board[a] &&
        board[a] === board[b] &&
        board[b] === board[c]
    );
}

function checkDraw() {
    return board.every(cell => cell !== null);
}

async function makeQuantumMove() {
    isProcessing = true;

    statusText.textContent = "QUANTUM MEASUREMENT...";

    try {
        const response = await fetch("/api/quantum-move", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                cell_a: selectedCells[0],
                cell_b: selectedCells[1]
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Quantum move failed");
        }

        const selectedCell = data.selected_cell;

        if (
            !Number.isInteger(selectedCell) ||
            selectedCell < 0 ||
            selectedCell > 8 ||
            board[selectedCell] !== null
        ) {
            throw new Error("Invalid or occupied selected cell");
        }

        board[selectedCell] = currentPlayer;

        cells[selectedCell].textContent = currentPlayer;
        cells[selectedCell].classList.add(
            currentPlayer.toLowerCase()
        );

        if (checkWinner()) {
            statusText.textContent =
                `PLAYER ${currentPlayer} WINS!`;
        } else if (checkDraw()) {
            statusText.textContent = "IT'S A DRAW!";
        } else {
            currentPlayer = currentPlayer === "X" ? "O" : "X";

            statusText.textContent =
                `PLAYER ${currentPlayer}'S TURN`;
        }

    } catch (error) {
        statusText.textContent = error.message;
        console.error(error);

    } finally {
        selectedCells = [];
        cells.forEach(cell => cell.classList.remove("selected"));
        isProcessing = false;
    }
}

cells.forEach((cell, index) => {
    cell.addEventListener("click", () => {

        if (isProcessing || board[index] !== null) return;

        if (selectedCells.includes(index)) return;

        selectedCells.push(index);
        cell.classList.add("selected");

        if (selectedCells.length === 1) {
            statusText.textContent =
                "SELECT YOUR SECOND CELL";
        }

        if (selectedCells.length === 2) {
            makeQuantumMove();
        }
    });
});

resetButton.addEventListener("click", () => {

    if (isProcessing) return;

    board = Array(9).fill(null);
    currentPlayer = "X";
    selectedCells = [];

    cells.forEach((cell, index) => {
        cell.textContent = index + 1;
        cell.classList.remove("x", "o", "selected");
    });

    statusText.textContent = "PLAYER X'S TURN";
});