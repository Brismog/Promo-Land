def linear_search(offers, brand_name):

    matching_offers = [] # To store brand input
    comparisons = 0 # To count the checked records
    brand_name = brand_name.strip().lower() # Remove spaces and lower case

    for offer in offers:
        comparisons += 1
        offer_brand = offer["brand_name"].strip().lower()

        if offer_brand == brand_name: 
            matching_offers.append(offer)

    return matching_offers, comparisons