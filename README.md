# Shopping-Planner-Budgeting
Gorup Project

This project was chosen to create the best combination of items that you can buy when shopping for necessary items.
We compared 3 algorithms for creating the best combination of items without going over budget.

The three Algorithms are:

Dynamic Programming(0/1 knapsack)
Greedy Algorithm
Brute force algorithm

  The Dynamic.py file finds the best combination of items using dynamic programming.
  The Greedy.py file Selects items based on Priority-to-price ratio 
  BruteForce.py file checks every possible combination to create the best combination of items

RUN THE PROGRAM:
  To run this program all you have to do is run it then insert the number of items you want, the only options
  are 5,10,15,20. 
  
  The next input is the budget. The budget can be a random number but for the sake of the experiment stick to the recommended budgets

  The output should be the selected items, total cost, total priority, remaining budget, and lastly the runtime.


OUTPUT: the output should show that Dynamic programming and Brute force result in the best combination of items. Greedy should
run faster than the other two but does not always produce the best combination. 

The first 4 cases will result in the same combinations, however we later prove dynamic programming to be the better algorithm
for this experiment by forcing two cases: 
  20 items and $96, 
  10 items and $25
