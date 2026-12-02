def hash_function(brand_name, table_size):
    total = 0
    brand_name = brand_name.lower()

    for character in brand_name:
        total += ord(character) # Convert character to ASCII

    index = total % table_size # Remainder
    return index


class HashTable:
    def __init__(self, table_size): # Table size
        self.table_size = table_size # To save the table inside the object
        self.table = [None] * table_size
        
    def insert(self, offer): # To store brand and its offer
        brand_name = offer["brand_name"]
        index = hash_function(brand_name, self.table_size)

        for i in range(self.table_size):
            if self.table[index] is None: # If empty position 
                self.table[index] = [brand_name, [offer]] # store brand name and offer
                return
            
            elif self.table[index][0].lower() == brand_name.lower(): # If already exist
                self.table[index][1].append(offer) # Store additional offer to the brand if any
                return

        index = (index + 1) % self.table_size # Next position/ Wrap around if on last index

    def search(self, brand_name):
        index = hash_function(brand_name, self.table_size)
        comparisons = 0 

        for i in range(self.table_size): 
            comparisons += 1
            if self.table[index] is None: # Null value handling 
                return[], comparisons

            elif self.table[index][0].lower() == brand_name.lower(): # Return if exist
                return self.table[index][1], comparisons

            index = (index + 1) % self.table_size # Check the next position

        return [], comparisons

