#create sandwich lists
sandwich_orders = ['pbj', 'toast', 'ketchup']
finished_sandwiches = []

#move each sandwich_order to finished_sandwiches
for order in range(len(sandwich_orders)):
    current = sandwich_orders.pop()
    print(f"I made your {current}.")
    finished_sandwiches.append(current)

#print list of sandwiches 
print("\nYour full order was made:")
for sandwich in finished_sandwiches:
    print(f"-{sandwich}")