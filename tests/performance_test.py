import time
from src.data_loader import load_offers
from Algorithms.linear_search import linear_search
from Algorithms.binary_search import binary_search
from Algorithms.hash_search import HashTable

offers = load_offers() # Load the dataset and choose a brand to search for
brand_name = "Nike"

#------------------------

unique_brands = set() # Count the brands - no duplicate
for offer in offers:
    unique_brands.add(offer["brand_name"].lower())


table_size = max(10, len(unique_brands) * 2) # Smaller load factor 
hash_table = HashTable(table_size)

for offer in offers:
    hash_table.insert(offer)

repetitions = 1000

#------------------------

# Measure the time taken by linear search
start_time = time.perf_counter()

for i in range(repetitions):
    linear_results, linear_comparisons = linear_search(offers, brand_name)

end_time = time.perf_counter()
linear_time = (end_time - start_time) / repetitions


# Measure the time taken by binary search
start_time = time.perf_counter()

for i in range(repetitions):
    binary_results, binary_comparisons = binary_search(offers, brand_name)

end_time = time.perf_counter()
binary_time = (end_time - start_time) / repetitions


# Measure the time taken by hash search
start_time = time.perf_counter()

for i in range(repetitions):
    hash_results, hash_comparisons = hash_table.search(brand_name)

end_time = time.perf_counter()
hash_time = (end_time - start_time) / repetitions

#------------------------

# Print the results for all three searches
print("\n========== Performance Test ==========")
print(f"Dataset size: {len(offers)}")
print(f"Number of brands: {len(unique_brands)}")
print(f"Search brand: {brand_name}")
print(f"Repetitions: {repetitions}")


print("\n---------- Linear Search ----------")
print(f"Offers found: {len(linear_results)}")
print(f"Comparisons: {linear_comparisons}")
print(f"Average time: {round(linear_time * 1000, 6)} ms")


print("\n---------- Binary Search ----------")
print(f"Offers found: {len(binary_results)}")
print(f"Comparisons: {binary_comparisons}")
print(f"Average time: {round(binary_time * 1000, 6)} ms")


print("\n---------- Hash Search ----------")
print(f"Offers found: {len(hash_results)}")
print(f"Comparisons: {hash_comparisons}")
print(f"Average time: {round(hash_time * 1000, 6)} ms")


# Run using: python -m tests.performance_test