import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize

# --- 1. Kinetics Engine & Constants ---
C_A0 = 1.0  # Initial concentration of A (mol/L)
R = 8.314   # Gas constant (J/mol*K)

# Arrhenius parameters: Pre-exponential factor (A) and Activation Energy (Ea in J/mol)
A1, Ea1 = 1e5, 40000  # Reaction 1: A -> B
A2, Ea2 = 1e7, 60000  # Reaction 2: B -> C

def get_kinetics(t, T):
    """Calculates transient concentrations of A, B, and C at time t and temperature T"""
    k1 = A1 * np.exp(-Ea1 / (R * T))
    k2 = A2 * np.exp(-Ea2 / (R * T))
    
    # Concentration profiles based on analytic integrated batch reactor laws
    C_A = C_A0 * np.exp(-k1 * t)
    
    # FIX: Use np.where to handle arrays and scalars safely
    C_B = np.where(
        np.abs(k1 - k2) < 1e-6,
        k1 * C_A0 * t * np.exp(-k1 * t),
        (k1 * C_A0 / (k2 - k1)) * (np.exp(-k1 * t) - np.exp(-k2 * t))
    )
    
    C_C = C_A0 - C_A - C_B
    return C_A, C_B, C_C


def objective(x):
    """Objective function for SciPy optimizer (minimizing negative Yield of B)"""
    t, T = x
    _, C_B, _ = get_kinetics(t, T)
    return -C_B

# --- 2. Execute SciPy Optimization ---
initial_guess = [15.0, 350.0]
bounds = [(1.0, 100.0), (300.0, 500.0)]
result = minimize(objective, initial_guess, method='SLSQP', bounds=bounds)

opt_time, opt_temp = result.x
max_yield_B = -result.fun

print(f"Optimal Conditions Found -> Time: {opt_time:.2f} min, Temp: {opt_temp:.2f} K")

# --- 3. Visualization 1: 3D Surface Map ---
fig = plt.figure(figsize=(14, 6))

# Generate coordinate grids for plotting
t_mesh = np.linspace(10, 100, 50)
T_mesh = np.linspace(300, 380, 50)
T_grid, t_grid = np.meshgrid(T_mesh, t_mesh)
# Vectorize yield calculation over the grid
_, B_grid, _ = get_kinetics(t_grid, T_grid)

ax1 = fig.add_subplot(121, projection='3d')
surf = ax1.plot_surface(t_grid, T_grid, B_grid, cmap='viridis', edgecolor='none', alpha=0.8)
ax1.scatter(opt_time, opt_temp, max_yield_B, color='red', s=100, label='SciPy Global Max', zorder=10)

ax1.set_title('3D Parameter Optimization Space', fontsize=12, pad=10)
ax1.set_xlabel('Reaction Time (min)')
ax1.set_ylabel('Temperature (K)')
ax1.set_zlabel('Yield of Product B (mol/L)')
ax1.legend()

# --- 4. Visualization 2: 2D Dynamic Yield Curve ---
ax2 = fig.add_subplot(122)
time_steps = np.linspace(0, 100, 300)

# Evaluate concentrations over time at the calculated optimal temperature
C_A_opt, C_B_opt, C_C_opt = get_kinetics(time_steps, opt_temp)

ax2.plot(time_steps, C_A_opt, label='Reactant A', color='#d62728', linewidth=2)
ax2.plot(time_steps, C_B_opt, label='Desired Product B', color='#2ca02c', linewidth=2.5)
ax2.plot(time_steps, C_C_opt, label='Byproduct C', color='#7f7f7f', linewidth=1.5, linestyle='--')

# Vertical line highlighting the exact target optimal shutdown time
ax2.axvline(opt_time, color='black', linestyle=':', alpha=0.7)
ax2.scatter(opt_time, max_yield_B, color='red', s=70, zorder=5)
ax2.annotate(f'Max Yield: {max_yield_B:.3f}\nat {opt_time:.1f} min',
             xy=(opt_time, max_yield_B), xytext=(opt_time + 5, max_yield_B - 0.15),
             arrowprops=dict(arrowstyle='->', color='black', lw=1))

ax2.set_title(f'Dynamic Concentration Profile at Constant T = {opt_temp:.1f} K', fontsize=12)
ax2.set_xlabel('Reaction Time (minutes)')
ax2.set_ylabel('Concentration (mol/L)')
ax2.grid(True, linestyle=':', alpha=0.6)
ax2.legend(frameon=True, facecolor='white', edgecolor='none')

plt.tight_layout()
plt.show()
