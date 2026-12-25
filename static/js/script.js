const cells = document.querySelectorAll(".cell");
const statusText = document.getElementById("status");
const resetButton = document.getElementById("reset-button");

let board = Array(9).fill(null);
let currentPlayer = "X";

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

cells.forEach((cell, index) => {
    cell.addEventListener("click", () => {
        if (board[index] !== null || checkWinner()) return;

        board[index] = currentPlayer;
        cell.textContent = currentPlayer;
        cell.classList.add(currentPlayer.toLowerCase());

        if (checkWinner()) {
            statusText.textContent = `PLAYER ${currentPlayer} WINS!`;
            return;
        }

        if (board.every(value => value !== null)) {
            statusText.textContent = "IT'S A DRAW!";
            return;
        }

        currentPlayer = currentPlayer === "X" ? "O" : "X";
        statusText.textContent = `PLAYER ${currentPlayer}'S TURN`;
    });
});

resetButton.addEventListener("click", () => {
    board = Array(9).fill(null);
    currentPlayer = "X";

    cells.forEach(cell => {
        cell.textContent = Number(cell.dataset.index) + 1;
        cell.classList.remove("x", "o");
    });

    statusText.textContent = "PLAYER X'S TURN";
});
async function testBackend() {
    const response = await fetch("/api/quantum-move", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            cell_a: 2,
            cell_b: 7
        })
    });

    const result = await response.json();

    console.log(result);
}

testBackend();