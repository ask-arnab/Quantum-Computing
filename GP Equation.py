import numpy as np
from qmsolve import Hamiltonian, Solver, System1D

# Define system parameters
x_min = -5.0
x_max = 5.0
N = 100
omega = 1.0  # Harmonic oscillator frequency
g = 1.0     # Interaction strength

# Define the harmonic oscillator potential
def harmonic_oscillator_potential(x):
    return 0.5 * omega**2 * x**2

# Define the GPE Hamiltonian
def gpe_hamiltonian(x, wavefunction):
    potential_energy = harmonic_oscillator_potential(x)
    kinetic_energy = -0.5 * wavefunction.second_derivative(x)
    interaction_energy = g * np.abs(wavefunction)**2
    return kinetic_energy + potential_energy + interaction_energy

# Create a 1D system
system = System1D(x_min=x_min, x_max=x_max, N=N)

# Define the Hamiltonian
H = Hamiltonian(potential=gpe_hamiltonian, kinetic_operator='finite_difference')

# Create a Solver object
solver = Solver(hamiltonian=H, system=system)

# Solve the GPE
ground_state = solver.solve_ground_state()

# Extract the ground state wave function
ground_state_wavefunction = ground_state.wavefunction

# Analyze the results as needed
# For example, you can plot the probability density:
import matplotlib.pyplot as plt
x_values = np.linspace(x_min, x_max, N)
plt.plot(x_values, np.abs(ground_state_wavefunction)**2)
plt.xlabel('Position')
plt.ylabel('Probability Density')
plt.title('Ground State Probability Density')
plt.show()
