import time

def dynamic_programming(items, budget):
   n = len(items)
   
   # Initialise DP tables
   dp = [[0] * (budget + 1) for _ in range(n + 1)]
   cost = [[0] * (budget + 1) for _ in range(n + 1)]
   selected = [[False] * (budget + 1) for _ in range(n + 1)]
   
   # Fill the DP tables
   for i in range(1, n + 1):
      name, price, priority = items[i - 1]
      
      for b in range(budget + 1):
      
         # Exclude the current item
         skip_priority = dp[i - 1][b]
         skip_cost = cost[i - 1][b]
         
         # Include the current item if it fits
         if price <= b:
            take_priority = dp[i - 1][b - price] + priority
            take_cost = cost[i - 1][b - price] + price
            
            # Select the better option
            if (take_priority > skip_priority or
               (take_priority == skip_priority and
               take_cost < skip_cost)):
               dp[i][b] = take_priority
               
               cost[i][b] = take_cost
               selected[i][b] = True


            else:
               dp[i][b] = skip_priority
               cost[i][b] = skip_cost

         else:
            dp[i][b] = skip_priority
            cost[i][b] = skip_cost
            
   # Traceback to identify selected items
   chosen_items = []
   remaining_budget = budget
   
   for i in range(n, 0, -1):
      if selected[i][remaining_budget]:
         item = items[i - 1]
         chosen_items.append(item)
         remaining_budget -= item[1]

   chosen_items.reverse()
   
   # Calculate final results
   total_cost = sum(item[1] for item in chosen_items)
   total_priority = sum(item[2] for item in chosen_items)
   
   return chosen_items, total_cost, total_priority

# Sample shopping list
items = [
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

if number_of_items == 5:
   test_items = items[:5]
elif number_of_items == 10:
   test_items = items[:10]
elif number_of_items == 15:
   test_items = items[:15]
elif number_of_items == 20:
   test_items = items[:20]
else:
   print("Invalid number of items.")
   test_items = []

# Execute the algorithm
start_time = time.perf_counter()

chosen, total_cost, total_priority = dynamic_programming(
   test_items, budget
)

end_time = time.perf_counter()
runtime = end_time - start_time

# Display the results
print("Selected Shopping Items:")

for name, price, priority in chosen:
   print(f"{name} - Price: ${price}, Priority: {priority}")


print("\nTotal Cost: $", total_cost)
print("Total Priority Score:", total_priority)
print("Remaining Budget: $", budget - total_cost)
print("Dynamic Programming Runtime:", runtime, "seconds")