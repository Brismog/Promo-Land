from src.data_loader import load_offers
from Algorithms.linear_search import linear_search

offers = load_offers() # Load all offers from the dataset
results, comparisons = linear_search(offers, "Nike") # Search for offers from Nike

#------------------------

print("\nSearch results:\n")

for offer in results:
    print(f"{offer['brand_name']} - {offer['offer_title']}") # Show all the offers for the searched brand with their title 

print(f"\nTotal comparisons: {comparisons}") # Show how many comparisons were made

print(f"Total offers found: {len(results)}\n") # Show how many offers were found

#------------------------

# To run this test:
# python -m tests.test_linear_search