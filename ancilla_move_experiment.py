from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

# 9 board qubits + 1 ancilla
qc=QuantumCircuit(10)

#put ancilla into superposition(qubit 9)
qc.h(9)

#connect ancilla to selected cells
qc.cx(9,2)
qc.cx(9,7)

#calculate final state
state=Statevector.from_instruction(qc)

print("Final State:")
print(state.probabilities_dict())


qc.draw(output="mpl")