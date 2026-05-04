import numpy as np
import lzma
import collections
import math
import random

def calculate_shannon_entropy(sequence, k=1):
    """Calculates Shannon entropy for k-mers."""
    kmers = [sequence[i:i+k] for i in range(len(sequence) - k + 1)]
    counts = collections.Counter(kmers)
    total = len(kmers)
    entropy = 0
    for count in counts.values():
        p = count / total
        entropy -= p * math.log2(p)
    return entropy

def get_compression_ratio(sequence):
    """Calculates compression ratio using LZMA as a proxy for algorithmic complexity."""
    raw_data = sequence.encode('utf-8')
    compressed_data = lzma.compress(raw_data)
    return len(compressed_data) / len(raw_data)

def generate_random_dna(length):
    return "".join(random.choices("ATCG", k=length))

def generate_periodic_dna(length, pattern="ATCG"):
    return (pattern * (length // len(pattern) + 1))[:length]

def text_to_dna(text):
    """Encodes text to DNA bases (2 bits per base)."""
    binary = "".join(format(ord(c), '08b') for c in text)
    mapping = {'00': 'A', '01': 'T', '10': 'C', '11': 'G'}
    dna = "".join(mapping[binary[i:i+2]] for i in range(0, len(binary), 2))
    return dna

def parse_fasta(path):
    with open(path, 'r') as f:
        lines = f.readlines()
    return "".join(line.strip() for line in lines if not line.startswith(">"))

def calculate_autocorrelation(sequence, max_lag=100):
    """Calculates the probability of a match at various lags."""
    results = []
    L = len(sequence)
    for lag in range(1, max_lag + 1):
        matches = 0
        for i in range(L - lag):
            if sequence[i] == sequence[i+lag]:
                matches += 1
        results.append(matches / (L - lag))
    return results

def get_max_correlation_peak(correlations):
    # Expected match rate for random DNA is 0.25
    peaks = [c for c in correlations if c > 0.27] # Threshold above noise
    return max(peaks) if peaks else 0.25

def mutate_sequence(sequence, rate=0.01):
    """Introduces random point mutations at a given rate."""
    seq_list = list(sequence)
    bases = ['A', 'T', 'C', 'G']
    for i in range(len(seq_list)):
        if random.random() < rate:
            seq_list[i] = random.choice([b for b in bases if b != seq_list[i]])
    return "".join(seq_list)

def run_trials(sequence_func, trials=5):
    """Runs multiple trials to get mean and std dev for a sequence type."""
    ratios = []
    corrs = []
    for _ in range(trials):
        seq = sequence_func()
        ratios.append(get_compression_ratio(seq))
        corrs.append(get_max_correlation_peak(calculate_autocorrelation(seq)))
    return np.mean(ratios), np.std(ratios), np.mean(corrs), np.std(corrs)

def run_mutation_sensitivity_test(name, sequence, rates=[0.01, 0.05, 0.1, 0.2], trials=5):
    print(f"\n--- Mutation Sensitivity: {name} ---")
    print(f"{'Rate':<10} | {'Comp Ratio (Mean)':<18} | {'Max Corr (Mean)':<15}")
    print("-" * 55)
    
    results = []
    for rate in [0.0] + rates:
        trial_ratios = []
        trial_corrs = []
        for _ in range(trials):
            mutated = mutate_sequence(sequence, rate) if rate > 0 else sequence
            trial_ratios.append(get_compression_ratio(mutated))
            trial_corrs.append(get_max_correlation_peak(calculate_autocorrelation(mutated)))
        
        mean_r, std_r = np.mean(trial_ratios), np.std(trial_ratios)
        mean_c, std_c = np.mean(trial_corrs), np.std(trial_corrs)
        print(f"{rate:<10.2f} | {mean_r:<7.4f} (±{std_r:.4f}) | {mean_c:<7.4f} (±{std_c:.4f})")
        results.append({'rate': rate, 'mean_r': mean_r, 'std_r': std_r, 'mean_c': mean_c, 'std_c': std_c})
    return results

# --- Execution ---
print("DISCLAIMER: This analysis utilizes a shallow data scope and limited sample sizes.")
print("The findings are preliminary and intended as a proof-of-concept for the 'Invariant Code' framework.\n")

# 1. Load Data
sars_seq = parse_fasta('biological_reducibility/data/sars_cov_2.fasta')
gapdh_seq = parse_fasta('biological_reducibility/data/human_gapdh.fasta')
chr22_seq = parse_fasta('biological_reducibility/data/human_chr22_slice.fasta')
fly_white_seq = parse_fasta('biological_reducibility/data/fly_white_gene.fasta')
fly_chr2L_seq = parse_fasta('biological_reducibility/data/fly_chr2L_slice.fasta')

L_std = min(len(sars_seq), len(gapdh_seq), len(chr22_seq), len(fly_white_seq), len(fly_chr2L_seq))
print(f"Normalizing all sequences to {L_std} bp for fair comparison.\n")

def get_sample(seq): return seq[:L_std]

# Designed Logic (Human Text)
sample_text = """
The discovery of the invariant code suggests that biological systems are not merely complex, 
but are optimized to an algorithmic limit. Any modification to the specific structural 
signature of a functional gene results in a measurable decay of its topological identity.
"""
designed_seq = text_to_dna(sample_text * (L_std // len(sample_text) + 1))[:L_std]

sequences = {
    "SARS-CoV-2": get_sample(sars_seq),
    "Human GAPDH": get_sample(gapdh_seq),
    "Human Chr22 (NC)": get_sample(chr22_seq),
    "Fruit Fly White Gene": get_sample(fly_white_seq),
    "Fruit Fly Chr2L (NC)": get_sample(fly_chr2L_seq),
    "Designed Logic (Text)": designed_seq,
    "Random Noise": generate_random_dna(L_std),
    "Periodic": generate_periodic_dna(L_std)
}

print(f"{'Target':<25} | {'Comp Ratio (Mean)':<18} | {'Max Corr (Mean)':<15}")
print("-" * 80)

final_data = {}
for name, seq in sequences.items():
    # For static sequences, std dev will be low/zero, but we run trials for mutations
    mean_r, std_r, mean_c, std_c = run_trials(lambda s=seq: s, trials=3)
    print(f"{name:<25} | {mean_r:<7.4f} (±{std_r:.4f}) | {mean_c:<7.4f} (±{std_c:.4f})")
    final_data[name] = {'mean_r': mean_r, 'std_r': std_r, 'mean_c': mean_c, 'std_c': std_c}

# 3. Sensitivity Testing
sars_mut = run_mutation_sensitivity_test("SARS-CoV-2", get_sample(sars_seq))
gapdh_mut = run_mutation_sensitivity_test("Human GAPDH", get_sample(gapdh_seq))
chr22_mut = run_mutation_sensitivity_test("Human Chr22 (NC)", get_sample(chr22_seq))
fly_white_mut = run_mutation_sensitivity_test("Fruit Fly White Gene", get_sample(fly_white_seq))
fly_chr2L_mut = run_mutation_sensitivity_test("Fruit Fly Chr2L (NC)", get_sample(fly_chr2L_seq))
