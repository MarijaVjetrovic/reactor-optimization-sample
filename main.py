import numpy as np
from scipy.optimize import minimize

# --- 1. Constants & Kinetic Parameters ---
C_A0 = 1.0  # Initial concentration of A (mol/L)
R = 8.314   # Gas constant (J/mol*K)

# Arrhenius parameters: Pre-exponential factor (A) and Activation Energy (Ea in J/mol)
A1, Ea1 = 1e5, 40000  # Reaction 1: A -> B
A2, Ea2 = 1e7, 60000  # Reaction 2: B -> C

def get_rate_constants(T):
    """Calculate k1 and k2 at a specific temperature T (Kelvin)"""
    k1 = A1 * np.exp(-Ea1 / (R * T))
    k2 = A2 * np.exp(-Ea2 / (R * T))
    return k1, k2

# --- 2. Objective Function ---
def objective_function(x):
    """
    x[0] = reaction time (t) in minutes
    x[1] = reactor temperature (T) in Kelvin
    """
    t = x[0]
    T = x[1]
    
    k1, k2 = get_rate_constants(T)
    
    # Analytical solution for concentration of B in a batch reactor
    if abs(k1 - k2) < 1e-6: # Avoid division by zero
        C_B = k1 * C_A0 * t * np.exp(-k1 * t)
    else:
        C_B = (k1 * C_A0 / (k2 - k1)) * (np.exp(-k1 * t) - np.exp(-k2 * t))
        
    # Return negative C_B because SciPy only MINIMIZES
    return -C_B

# --- 3. Optimization Setup ---
# Initial guess: 10 minutes, 350 Kelvin
initial_guess = [10.0, 350.0]

# Operational boundaries (bounds on variables)
# Format: (min, max) for each variable
bounds = [
    (1.0, 100.0),   # Time bounds (min, max)
    (300.0, 500.0)   # Temperature bounds (min, max)
]

# Run optimization using SLSQP (ideal for bounded non-linear problems)
result = minimize(objective_function, initial_guess, method='SLSQP', bounds=bounds)

# --- 4. Display Results ---
if result.success:
    optimal_time = result.x[0]
    optimal_temp = result.x[1]
    max_yield_B = -result.fun  # Flip sign back to positive
    
    print("✅ Optimization Successful!")
    print(f"Optimal Reaction Time: {optimal_time:.2f} minutes")
    print(f"Optimal Temperature:   {optimal_temp:.2f} Kelvin ({optimal_temp - 273.15:.2f} °C)")
    print(f"Maximum Yield of B:    {max_yield_B:.4f} mol/L")
else:
    print("❌ Optimization failed:", result.message)
