from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

qc=QuantumCircuit(2)

#Applying hadamard gate so q0 is in superposition
qc.h(0)

#applying CNOT gate so that q0 and q1 becomes entangled
qc.cx(0,1) #bell state


state=Statevector.from_instruction(qc)
print("Statevector :", state)
print("Probabilities:",state.probabilities_dict())

qc.draw(output="mpl")