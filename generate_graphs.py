import matplotlib.pyplot as plt
import numpy as np

# Updated Data from Final Simulation (including Designed Logic)
targets = ["SARS-CoV-2", "Human GAPDH", "Human Chr22 (NC)", "Designed Logic (Text)", "Random Noise", "Periodic"]
comp_ratios = [0.3393, 0.3362, 0.1930, 0.0975, 0.3466, 0.0249]
comp_stds = [0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000] # Base static targets
max_corrs = [0.3065, 0.3095, 0.3465, 0.4962, 0.2772, 1.0000]
corr_stds = [0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000]

# Mutation Data (with Error Bars from trials)
rates = [0.00, 0.01, 0.05, 0.10, 0.20]
sars_c = [0.3065, 0.3050, 0.3011, 0.2967, 0.2857]
sars_s = [0.0000, 0.0029, 0.0041, 0.0042, 0.0032]
gapdh_c = [0.3095, 0.3063, 0.2998, 0.2917, 0.2852]
gapdh_s = [0.0000, 0.0019, 0.0054, 0.0016, 0.0043]
chr22_c = [0.3465, 0.3430, 0.3350, 0.3254, 0.3050]
chr22_s = [0.0000, 0.0012, 0.0022, 0.0030, 0.0083]

# Plot 1: The Invariant Code Map
plt.figure(figsize=(12, 8))
colors = ['#ef4444', '#f59e0b', '#16a34a', '#8b5cf6', '#64748b', '#2563eb']
markers = ['o', 's', '^', 'p', 'D', 'H']

for i in range(len(targets)):
    plt.scatter(comp_ratios[i], max_corrs[i], color=colors[i], marker=markers[i], s=120, label=targets[i], edgecolors='white', zorder=5)

# Annotation Offsets
offsets = {"SARS-CoV-2": (10, -10), "Human GAPDH": (-15, 15), "Human Chr22 (NC)": (10, 5), "Designed Logic (Text)": (10, 5), "Random Noise": (10, 5), "Periodic": (10, -10)}
for i, txt in enumerate(targets):
    off_x, off_y = offsets.get(txt, (5, 5))
    plt.annotate(txt, (comp_ratios[i], max_corrs[i]), xytext=(off_x, off_y), textcoords='offset points', fontsize=9, fontweight='bold', bbox=dict(boxstyle='round,pad=0.3', fc='white', ec='none', alpha=0.7))

plt.axvline(x=0.3466, color='#94a3b8', linestyle='--', alpha=0.5, label='Noise Floor')
plt.title("The Invariant Code: Functional Logic vs. Stochastic Noise", fontsize=14, fontweight='bold', pad=20)
plt.xlabel("Algorithmic Density (Compression Ratio)", fontsize=11)
plt.ylabel("Structural Invariance (Max Correlation)", fontsize=11)
plt.legend(loc='center left', bbox_to_anchor=(1, 0.5))
plt.grid(True, linestyle='--', alpha=0.2)
plt.tight_layout()
plt.savefig("biological_reducibility/knowledge_density_map.png", dpi=300)

# Plot 2: Structural Persistence (with error bars from mutations)
plt.figure(figsize=(10, 6))
plt.errorbar(rates, sars_c, yerr=sars_s, fmt='-o', color='#ef4444', label='Viral Program (SARS-CoV-2)', capsize=3, linewidth=2)
plt.errorbar(rates, gapdh_c, yerr=gapdh_s, fmt='-s', color='#f59e0b', label='Human Logic (GAPDH)', capsize=3, linewidth=2)
plt.errorbar(rates, chr22_c, yerr=chr22_s, fmt='--^', color='#16a34a', label='Redundant Buffer (Chr22)', capsize=3, linewidth=1.5)

plt.title("Structural Persistence: The Decay of Functional Logic (with Error Bars)", fontsize=12, fontweight='bold')
plt.xlabel("Error Rate (Stochastic Noise)", fontsize=10)
plt.ylabel("Structural Invariance (Max Correlation)", fontsize=10)
plt.legend()
plt.grid(True, alpha=0.2)
plt.tight_layout()
plt.savefig("biological_reducibility/mutation_sensitivity.png", dpi=300)
