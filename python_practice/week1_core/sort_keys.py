import heapq

products = [
    {"name": "Keyboard", "price": 49.99},
    {"name": "Monitor", "price": 199.99},
    {"name": "Mouse", "price": 24.99},
    {"name": "Laptop stand", "price": 49.99},
    {"name": "Headphones", "price": 89.99},
]

# Sort from lowest to highest price, using name to break ties.
by_price_then_name = sorted(
    products, key=lambda product: (product["price"], product["name"])
)
print("Sorted by price, then name:")
for product in by_price_then_name:
    print(f'{product["name"]}: ${product["price"]:.2f}')

# The largest prices come first; name breaks equal-price ties.
top_three_sorted = sorted(
    products,
    key=lambda product: (product["price"], product["name"]),
    reverse=True,
)[:3]
top_three_heap = heapq.nlargest(
    3, products, key=lambda product: (product["price"], product["name"])
)

print("\nTop 3 products by price (sorted):")
for product in top_three_sorted:
    print(f'{product["name"]}: ${product["price"]:.2f}')

print("\nTop 3 products by price (heapq.nlargest):")
for product in top_three_heap:
    print(f'{product["name"]}: ${product["price"]:.2f}')