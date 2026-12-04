import random
# 1. Create a dummy dataset (e.g., numbers 0 to 99)
data = list(range(100))

# 2. Set the seed for reproducibility
random.seed(42)

# 3. Create a copy and shuffle the dataset in place
shuffled_data = data.copy()
random.shuffle(shuffled_data)

# 4. Calculate the split index (80% for training)
split_idx = int(len(shuffled_data) * 0.8)
print(f"Split index for 80% training data: {split_idx}")
# 5. Split the data
train_set = shuffled_data[:split_idx]
test_set = shuffled_data[split_idx:]

print(f"Total items: {len(data)}")
print(f"Training set size (80%): {len(train_set)}")
print(f"Test set size (20%): {len(test_set)}")
print("\nFirst 10 train items:", train_set[:10])
print("First 10 test items:", test_set[:10])