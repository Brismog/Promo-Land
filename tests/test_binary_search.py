from src.data_loader import load_offers
from Algorithms.binary_search import binary_search

offers = load_offers()

#------------------------
print("\nSearch results:\n")

print("\nTesting a brand that does not exist: Ferrari") # Non-existence brand
results, comparisons = binary_search(offers, "Ferrari")

print(f"Total comparisons: {comparisons}")
print(f"Total offers found: {len(results)}\n")

#------------------------

print("\nTesting an empty search:") # Null Value
results, comparisons = binary_search(offers, "")

print(f"Total comparisons: {comparisons}")
print(f"Total offers found: {len(results)}\n")

#------------------------

print("\nSearch for an existing brand: Nike\n") # Existing value 
results, comparisons = binary_search(offers, "Nike")

for offer in results:
    print(f"{offer['brand_name']} - {offer['offer_title']}")
    
print(f"\nTotal comparisons: {comparisons}")
print(f"Total offers found: {len(results)}\n")

#------------------------

# Run the test from the terminal:
# python -m tests.test_binary_search