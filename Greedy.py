import time

def greedy_algorithm(items, budget):

   #Priority/price ratio
   sort_items = sorted(
      items,
      key=lambda item:item[2] / item[1],
      reverse = True
   )
   
   #Create a chosen items list. 
   #set the total cost and priority to 0
   chosen_items = []
   total_cost = 0
   total_priority = 0
   
   
   
   for item in sort_items:
      name, price, priority = item
      
   #if item is within budget choose that item 
      if total_cost + price <= budget:
         chosen_items.append(item)
         total_cost += price
         total_priority += priority
   #return the information on those values including totals      
   return chosen_items, total_cost, total_priority
      
# list of 20 items      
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
#ask user how many items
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
   
#Execute Greedy algo
start_time = time.perf_counter()

chosen, total_cost, total_priority, = greedy_algorithm(
   test_items, budget
)

end_time = time.perf_counter()
runtime = end_time - start_time

#Display the results
print("\nGreedy Algorithm Results:")
print("Selected Shopping Items:")

for name, price, priority in chosen:
   ratio = priority/price
   print(f"{name} - Price: ${price}, Priority: {priority}")
   
print("\nTotal Cost: $", total_cost)
print("Total Priority Score:", total_priority)
print("Remaining Budget: $", budget - total_cost)
print("Greedy Runtime:" , runtime, "seconds")