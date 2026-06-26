
# Chemical Batch Reactor Optimization & Visualization 🧪💻

This repository contains a Python application that models, optimizes, and visualizes a multi-stage non-linear chemical reaction network inside a batch reactor. 

Using **SciPy**, the script dynamically sweeps across operational boundaries to identify the exact reaction time (t) and temperature (T) needed to maximize the yield of a intermediate target product before it degrades into secondary byproducts.

---

## 🔬 Problem Statement
The system models a competitive series reaction network:
\[A \xrightarrow{k_1} B \xrightarrow{k_2} C\]

* **Component A:** Raw Reactant.
* **Component B:** Desired Target Product (yield maximized via optimization).
* **Component C:** Unwanted Over-processed Byproduct.

Because reaction kinetics are governed by the Arrhenius equation, temperature changes alter the reaction velocities non-linearly. The objective is to calculate the perfect balance point where production peaks right before thermal decay dominates.

---

## 🛠️ Features & Project Highlights
- **Mathematical Optimization:** Utilizes `scipy.optimize.minimize` with Sequential Quadratic Programming (`SLSQP`) to handle continuous variable bound constraints.
- **Dynamic Grid Calculations:** Employs vectorized `numpy.where` conditional routing to safely handle dual scalar-vector matrix inputs without evaluating ambiguous truth arrays.
- **Advanced Visualizations:** Generates dual-pane data dashboards via `matplotlib`:
  1. A **3D Parameter Surface Mesh** displaying the global optimization topology.
  2. A **2D Dynamic Kinetic Profile** showing structural concentration changes over time.

---

## 📦 Project Installation

Ensure you have Python installed on your machine. You can set up the required dependencies (`numpy`, `scipy`, and `matplotlib`) using the bundled `pip` utility via your system terminal:

```bash
python -m pip install numpy scipy matplotlib
```

---

## 🚀 How to Run the Script

Navigate to your local repository directory and run the main application entry point using your Python interpreter environment:

```bash
python main2.py
```

---

## 📊 Sample Architecture & Output

When executed successfully, the application prints out the optimal metrics inside the console and populates the graphical user interface visualization window:

```text
✅ Optimization Successful!
Optimal Conditions Found -> Time: 15.54 min, Temp: 372.15 K
Maximum Yield of B:    0.6384 mol/L
```

### 🗺️ Visualization Previews

| 3D Parameter Surface Map | 2D Dynamic Reactor Profile |
| :---: | :---: |
| *Visualizes the complete operational bounds ridge and showcases where the SciPy solver anchors.* | *Maps out the exact conversion slopes of components A, B, and C over the timeline.* |

---

## 👥 Author
- Your Name / GitHub Handle - [@yourusername](https://github.com)

*Feel free to star this repository if you found it useful for engineering optimization architectures!*
