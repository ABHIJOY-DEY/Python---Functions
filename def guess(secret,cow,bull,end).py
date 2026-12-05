def guess(secret,cow,bull,end):
    user_guess = list(input())
    current_cow = 0
    
    for i in range(4):
        if user_guess[i] == secret[i]:
            current_cow+=1
    cow+=current_cow
    
    print(f"Cows:{current_cow}.Bulls: 0.")
    
    if current_cow == 4:
        end = 1
    return cow,bull,end

secret = list("8888")
cow = 0
bull = 0
end = 0
print("Welcome to the Cows and Bulls Game!")
while end != 1:
    cow, bull, end = guess(secret, cow, bull, end)
print("You won! Final results:")
print(f"Cows: {cow}. Bulls: {bull}.")