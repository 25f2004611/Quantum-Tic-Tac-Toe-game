from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
import matplotlib.pyplot as plt

#create a quantum circuit with 1 qubit 
qc=QuantumCircuit(9)

#applying hadamard gate
qc.h(0)
qc.h(1)
qc.h(2)
qc.h(3)
qc.h(4)
qc.h(5)
qc.h(6)
qc.h(7)
qc.h(8)

state=Statevector.from_instruction(qc)
print(state)
print(state.probabilities_dict())

#visualize the circuit
qc.draw(output="mpl")
plt.show()