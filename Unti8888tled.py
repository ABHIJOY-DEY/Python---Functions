
def total_cost(item_cost):
    total = item_cost*1.08
    res = f"{total:.2f}"
    print("Item Cost:",item_cost)
    print("Sales Tax Rate: 8.0%")
    print("Total Cost:",res)

item_cost = float(input())
total_cost(item_cost)