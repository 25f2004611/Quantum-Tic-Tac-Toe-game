from qiskit import QuantumCircuit
import matplotlib.pyplot as plt


#create a quantum circuit with 9 qubits
qc=QuantumCircuit(9)

#Display the circuit
qc.draw(output="mpl")
plt.show()
