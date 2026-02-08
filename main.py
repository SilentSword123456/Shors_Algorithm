from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler

def main():
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure_all()

    # Run on IBM
    service = QiskitRuntimeService(channel="ibm_quantum_platform")
    backend = AerSimulator()

    # TRANSPILE the circuit for the backend
    qc_transpiled = transpile(qc, backend, optimization_level=3)

    # Run transpiled circuit
    sampler = Sampler(backend)
    job = sampler.run([qc_transpiled], shots=1024)
    result = job.result()
    counts = result[0].data.meas.get_counts()

    print(counts)

if __name__ == "__main__":
    main()