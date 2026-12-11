
from itertools import combinations
import time

# Brute Force
def brute_force(items, budget):
   #2^n possible subsets, limit the input to 20 items
   if len(items) > 20:
      raise ValueError("Brute force supports at most 20 items.")
   if budget < 0:
      raise ValueError("The budget must be nonnegative.")

   # Make sure every item has a priority in the required range
   if any(not 1 <= priority <= 10 for _, _, priority in items):
      raise ValueError("Each item must have a priority between 1 and 10.")

   # The empty cart is the starting solution
   best_items = []
   best_cost = 0
   best_priority = 0

   # Try subsets for every size
   for size in range(len(items) + 1):
      # Each subset uses a shopping list position at most once
      for subset in combinations(items, size):
         subset_cost = sum(price for _, price, _ in subset)

         # Skip this subset if it costs more than the budget
         if subset_cost > budget:
            continue
         # Add the priority points for every item in the affordable subset
         subset_priority = sum(priority for _,_, priority in subset )

         # Save a higher- scoring subset. If scores tie, keep the cheaper one
         if(
            subset_priority > best_priority
            or (
               subset_priority == best_priority
               and subset_cost < best_cost
            )
         ):
            best_items = list(subset)
            best_cost = subset_cost
            best_priority = subset_priority

   # Return the smae three values, in the same order as dynamic programming
   return best_items, best_cost, best_priority
items=[
   ("Apple Earpods", 20, 5),
   ("Caged Free Eggs", 3, 10),
   ("Bic 0.7 Mechanical Pencil", 3, 9),
   ("Women Men Short Sleeve", 15, 6),
   ("UNO", 15, 2),
   
   ("The Shining paperback book", 17, 3),
   ("iLive Gentle Wake Alarm Clocks", 40, 6),
   ("2% Reduced Fat Milk", 4, 10),
   ("Five Star College Ruled Notebook", 7, 9),
   ("Seriously, So Good Cook book", 18, 5),
   
   ("Iphone Charger", 20, 8),
   ("Nature's own honey wheat bread", 4, 9),
   ("Nintendo's Legend of Zelda video game", 70, 2),
   ("SwissGear Laptop 18.5 Backpack", 50, 8),
   ("Fruit of the Loom ankle socks", 10, 6),
   
  ("JBL portable speaker ", 80, 1),
  ("Coverse Adult street Mid sneaker ", 65, 7),
  ("Grass fed Sirloin Steak 12 0z", 16, 5),
  ("Lego Starwars Millennium Falcon", 68, 2),
  ("Owala 24 fl oz water bottle", 30, 8),

]
number_of_items = int(
   input("How many items? (5,10,15,20): ")
)

budget = int(input("Enter your budget: $"))

if number_of_items in [5,10,15,20]:
   test_items = items [:number_of_items]
else:
   print ("Invalid number of items.")
   test_items = []
   
start_time = time.perf_counter()

chosen, total_cost, total_priority, = brute_force(
   test_items, budget
)

end_time = time.perf_counter()
runtime = end_time - start_time

print("\nBrute Force Results:")
print("Selected Shopping Items:")

for name, price, priority in chosen:
   ratio = priority/price
   print(f"{name} - Price: ${price}, Priority: {priority}")
   
print("\nTotal Cost: $", total_cost)
print("Total Priority Score:", total_priority)
print("Remaining Budget: $", budget - total_cost)
print("Brute force runtime:" , runtime, "seconds")