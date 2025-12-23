import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import os

if not os.path.exists("images"):
    os.makedirs("images")

def grover_search_11():
    #create 2 qubits.
    qr = QuantumRegister(2, name = "q")
    cr = ClassicalRegister(2, name = "c")
    qc = QuantumCircuit(qr, cr)

    # Step 1: Initialize qubits to |00> state and apply Hadamard gates
    qc.h([0, 1])
    qc.barrier()

    # Step 2: Oracle for |11> state
    qc.cz(0, 1)
    qc.barrier()

    # Step 3: Diffusion operator
    qc.h([0, 1])
    qc.x([0, 1])

    qc.cz(0, 1) # Inversion about the mean

    qc.x([0, 1])
    qc.h([0, 1])
    qc.barrier()

    # Step 4: Measurement
    qc.measure([0, 1], [0, 1])


    path_circuit = "images/grover_circuit_11.png"
    qc.draw('mpl', filename=path_circuit)
    print(f"Grover's Circuit for |11> state saved at {path_circuit}")

    simulator = AerSimulator()
    qc_transpile = transpile(qc, simulator)
    job = simulator.run(qc, shots=1000)

    try : 
        results = job.result().get_counts()

        print(f"Results : {results}")

        path_hist = "images/grover_histogram_11.png"
        fig = plot_histogram(results, title="Grover's Search for |11> State")
        fig.savefig(path_hist)
        print(f"Grover's Histogram for |11> state saved at {path_hist}")

        success = results.get('11', 0)
        rate = (success / 1000) * 100
        print(f"Success Rate for |11> state: {rate}%")
    except Exception as e:
        print(f"An error occurred during simulation: {e}")
        print(f"Job status: {job.status()}")

if __name__ == "__main__":
    grover_search_11()