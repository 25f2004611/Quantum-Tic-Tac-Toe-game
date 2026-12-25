from qiskit import ClassicalRegister
from qiskit.primitives import StatevectorSampler

def measure_move(qc, ancilla=9):

    measure_qc = qc.copy()

    classical = ClassicalRegister(1, "result")
    measure_qc.add_register(classical)

    measure_qc.measure(ancilla, classical[0])

    sampler = StatevectorSampler()
    job = sampler.run([measure_qc], shots=1)

    result = job.result()
    counts = result[0].data.result.get_counts()

    outcome = next(iter(counts))
    return int(outcome.replace(" ", "")[-1])