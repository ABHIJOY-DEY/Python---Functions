def analyze_string(input_string):
    U,L,D,S = 0,0,0,0
    for i in input_string:
        if i in 'QWERTYUIOPASDFGHJKLZXCVBNM':
            U+=1
        elif i in 'qwertyuiopasdfghjklzxcvbnm':
            L+=1
        elif i in '1234567890':
            D+=1
        else:
            S+=1
    
    print("Uppercase letters:",U)
    print("Lowercase letters:",L)
    print("Digits:",D)
    print("Special characters:",S)

input_string = input()
analyze_string(input_string)