import statistics
import math

# Sample list of scores
scores = [85, 90, 75, 90, 100, 80, 95]

# ==========================================
# 1. MANUAL CALCULATIONS (By Hand)
# ==========================================

# Mean (Average)
manual_mean = sum(scores) / len(scores)

# Median (Middle value)
sorted_scores = sorted(scores)
n = len(sorted_scores)
if n % 2 == 1:
    manual_median = sorted_scores[n // 2]
else:
    manual_median = (sorted_scores[(n // 2) - 1] + sorted_scores[n // 2]) / 2

# Mode (Most frequent value)
frequency = {}
for score in scores:
    frequency[score] = frequency.get(score, 0) + 1

max_freq = max(frequency.values())
# Identify all keys with max frequency
modes = [key for key, val in frequency.items() if val == max_freq]
# If multiple modes exist, we usually select the first one or list them all.
manual_mode = modes[0]

# Variance (Sample Variance, dividing by N-1)
mean_diff_squares = [(x - manual_mean) ** 2 for x in scores]
manual_variance = sum(mean_diff_squares) / (n - 1)

# Standard Deviation (Square root of variance)
manual_stdev = math.sqrt(manual_variance)

# ==========================================
# 2. COMPARISON WITH STATISTICS MODULE
# ==========================================
print("--- Manual vs. Built-in Module Comparison ---")
print(f"Mean:      Manual = {manual_mean:.4f} | Built-in = {statistics.mean(scores):.4f}")
print(f"Median:    Manual = {manual_median:.4f} | Built-in = {statistics.median(scores):.4f}")
print(f"Mode:      Manual = {manual_mode:.4f} | Built-in = {statistics.mode(scores):.4f}")
print(f"Variance:  Manual = {manual_variance:.4f} | Built-in = {statistics.variance(scores):.4f}")
print(f"Std Dev:   Manual = {manual_stdev:.4f} | Built-in = {statistics.stdev(scores):.4f}")