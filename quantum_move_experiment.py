from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector


def quantum_move(cell_a,cell_b):

   #create 9 qubits for board cells
    qc=QuantumCircuit(9)

    #Applying hadamard gate on cell_a (superposition)
    qc.h(cell_a)

    #Applying cnot gate so both qubits become entagled
    qc.cx(cell_a,cell_b)

    return qc



qc=quantum_move(2,7)
#calculate quantum state
state=Statevector.from_instruction(qc)

# print("Final state:")
# print(state)

# print("\nProbabilities :")
# print(state.probabilities_dict())

#draw the circuit
qc.draw(output="mpl")
print(state.dims())
print(state.num_qubits)
print(state.data)
