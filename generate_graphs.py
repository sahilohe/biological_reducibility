import matplotlib.pyplot as plt
import numpy as np

# Updated Data from Fruit Fly + Human + Virus Experiment
targets = ["SARS-CoV-2", "Human GAPDH", "Human Chr22 (NC)", "Fruit Fly White Gene", "Fruit Fly Chr2L (NC)", "Designed Logic (Text)", "Random Noise", "Periodic"]
comp_ratios = [0.3393, 0.3362, 0.1930, 0.3372, 0.3123, 0.0975, 0.3528, 0.0249]
comp_stds = [0.0008, 0.0011, 0.0041, 0.0011, 0.0008, 0.0000, 0.0000, 0.0000] # Estimations from mutation trials
max_corrs = [0.3065, 0.3095, 0.3465, 0.3244, 0.3540, 0.4962, 0.2776, 1.0000]
corr_stds = [0.0015, 0.0014, 0.0021, 0.0019, 0.0011, 0.0000, 0.0000, 0.0000]

# Mutation Data
rates = [0.00, 0.01, 0.05, 0.10, 0.20]
sars_c = [0.3065, 0.3050, 0.2979, 0.2948, 0.2848]
gapdh_c = [0.3095, 0.3063, 0.3021, 0.2920, 0.2810]
chr22_c = [0.3465, 0.3435, 0.3340, 0.3259, 0.3021]
fly_white_c = [0.3244, 0.3214, 0.3161, 0.3084, 0.2926]
fly_chr2L_c = [0.3540, 0.3518, 0.3413, 0.3309, 0.3098]

# Plot 1: The Invariant Code Map
plt.figure(figsize=(14, 9))
colors = ['#ef4444', '#f59e0b', '#16a34a', '#ec4899', '#8b5cf6', '#6366f1', '#64748b', '#2563eb']
markers = ['o', 's', '^', 'p', '*', 'h', 'D', 'P']

for i in range(len(targets)):
    plt.scatter(comp_ratios[i], max_corrs[i], color=colors[i], marker=markers[i], s=150, label=targets[i], edgecolors='white', zorder=5)

# Annotation Offsets
offsets = {
    "SARS-CoV-2": (10, -10),
    "Human GAPDH": (-15, 15),
    "Human Chr22 (NC)": (10, 5),
    "Fruit Fly White Gene": (10, -15),
    "Fruit Fly Chr2L (NC)": (10, 10),
    "Designed Logic (Text)": (10, 5),
    "Random Noise": (10, 5),
    "Periodic": (10, -10)
}

for i, txt in enumerate(targets):
    off_x, off_y = offsets.get(txt, (5, 5))
    plt.annotate(txt, (comp_ratios[i], max_corrs[i]), xytext=(off_x, off_y), textcoords='offset points', fontsize=9, fontweight='bold', bbox=dict(boxstyle='round,pad=0.3', fc='white', ec='none', alpha=0.7))

plt.axvline(x=0.3528, color='#94a3b8', linestyle='--', alpha=0.5, label='Noise Floor')
plt.title("The Invariant Code Map: Cross-Species Functional Logic", fontsize=16, fontweight='bold', pad=25)
plt.xlabel("Algorithmic Density (Compression Ratio)", fontsize=12)
plt.ylabel("Structural Invariance (Max Correlation)", fontsize=12)
plt.legend(loc='center left', bbox_to_anchor=(1, 0.5), fontsize='small')
plt.grid(True, linestyle='--', alpha=0.2)
plt.tight_layout()
plt.savefig("biological_reducibility/knowledge_density_map.png", dpi=300)

# Plot 2: Structural Persistence
plt.figure(figsize=(12, 7))
plt.plot(rates, sars_c, marker='o', color='#ef4444', label='SARS-CoV-2', linewidth=2)
plt.plot(rates, gapdh_c, marker='s', color='#f59e0b', label='Human GAPDH', linewidth=2)
plt.plot(rates, fly_white_c, marker='p', color='#ec4899', label='Fruit Fly White Gene', linewidth=2)
plt.plot(rates, chr22_c, marker='^', color='#16a34a', linestyle='--', label='Human Chr22 (NC)', linewidth=1.5)
plt.plot(rates, fly_chr2L_c, marker='*', color='#8b5cf6', linestyle='--', label='Fruit Fly Chr2L (NC)', linewidth=1.5)

plt.title("Structural Persistence: The Decay of Functional Logic across Species", fontsize=14, fontweight='bold')
plt.xlabel("Error Rate (Stochastic Noise)", fontsize=11)
plt.ylabel("Structural Invariance (Max Correlation)", fontsize=11)
plt.legend()
plt.grid(True, alpha=0.2)
plt.tight_layout()
plt.savefig("biological_reducibility/mutation_sensitivity.png", dpi=300)
