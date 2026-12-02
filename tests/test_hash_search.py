from Algorithms.hash_search import HashTable, hash_function

# Test dataset
offer_1 = {"brand_name": "Nike", "offer_title": "10% discount"}
offer_2 = {"brand_name": "Nike", "offer_title": "20% discount"}
offer_3 = {"brand_name": "Apple", "offer_title": "15% discount"}
offer_4 = {"brand_name": "Kine", "offer_title": "Test offer"}

# Hash table position 
print("\nHash position:")
print(f"Nike: {hash_function('Nike', 10)}")
print(f"Apple: {hash_function('Apple', 10)}")
print(f"Samsung: {hash_function('Samsung', 10)}")
print(f"Kine: {hash_function('Kine', 10)}")

hash_table = HashTable(10) # 10 spaces

# Add to the table
hash_table.insert(offer_1)
hash_table.insert(offer_2)
hash_table.insert(offer_3)
hash_table.insert(offer_4)

print("\nHash Table:")
print(f"{hash_table.table}\n")

#------------------------

print("\nNike offers:")
print(f"{hash_table.table[3][1]}\n") # Index 3(Nike), Index 1(offer)

#------------------------

print("\nCollision Test:") # Test collision handling
print(f"Nike index: {hash_function('Nike', 10)}")
print(f"Kine index: {hash_function('Kine', 10)}")
print("Nike stored at index 3")
print("Kine stored at index 4\n")

#------------------------

print("\nSearch for an existing brand: Nike") # Test existing brand
nike_offers, nike_comparisons = hash_table.search("Nike")

print(f"Nike offers: {nike_offers}")
print(f"Comparisons: {nike_comparisons}\n")

#------------------------

print("\nSearching for a brand that does not exist: Adidas") # Non-existing brand in the table
unknown_offers, unknown_comparisons = hash_table.search("Adidas")

print(f"Found offers for Adidas: {unknown_offers}")
print(f"Number of comparisons: {unknown_comparisons}\n")

#------------------------

print("\nSearch with lowercase letters: nike") # Lower case brand name
nike_offers, nike_comparisons = hash_table.search("nike")

print(f"Nike offers: {nike_offers}")
print(f"Number of comparisons: {nike_comparisons}\n")

#------------------------

print("\nSearch after a collision: Kine ") # Check the collision brand
kine_offers, kine_comparisons = hash_table.search("Kine")

print(f"Kine offers: {kine_offers}")
print(f"Number of comparisons: {kine_comparisons}\n")

#------------------------

# Run the test using:
# python -m tests.test_hash_search