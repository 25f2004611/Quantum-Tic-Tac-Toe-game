from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

def quantum_move(cell_a,cell_b):

    #Create 9 board qubits + 1 ancilla
    qc=QuantumCircuit(10)

    #Validate selected cells 
    if not(0<= cell_a <= 8 and 0<= cell_b <=8):
        raise ValueError("Cell numbers must be between 0 and 8")

    if cell_a==cell_b:
        raise ValueError("Select two different cells")

    # Put ancilla into superposition
    qc.h(9)

    #Ancilla controls both selected cells
    qc.cx(9,cell_a)
    qc.cx(9,cell_b)

    return qc


qc=quantum_move(2,7)
state=Statevector.from_instruction(qc)
print("Statevector :", state)
print("Probabilities: ",state.probabilities_dict())

qc.draw(output="mpl")