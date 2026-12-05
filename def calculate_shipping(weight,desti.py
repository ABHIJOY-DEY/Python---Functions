def calculate_shipping(weight,destination):
    price = 0.0
    if weight>0.0:
        if destination == "Domestic":
            price = weight*5.00
            print("Shipping cost to",destination,"for a",weight,"kg package:",f"{price:.2f}")
        elif destination == "International":
            price = weight*10.00
            print("Shipping cost to",destination,"for a",weight,"kg package:",f"{price:.2f}")
        elif destination == "Remote":
            price = weight*15.00
            print("Shipping cost to",destination,"for a",weight,"kg package:",f"{price:.2f}")
        else:
            print("Invalid destination.")
    else:
        print("Invalid weight. Weight must be greater than 0.")
if __name__ == "__main__":
    weight = float(input())
    destination = input()
    calculate_shipping(weight, destination)