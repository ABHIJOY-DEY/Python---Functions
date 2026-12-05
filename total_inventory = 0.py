total_inventory = 0
def add_to_inventory(count):
    global total_inventory
    total_inventory +=count
def main():
    n = int(input())
    for _ in range(n):
        count = int(input())
        add_to_inventory(count)
    print("Total Inventory:", total_inventory)

main()