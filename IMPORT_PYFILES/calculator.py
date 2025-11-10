import arithimatic

while True:
    ch = input("Enter an operator (+, -, *, /) or 'done' to exit: ")

    if ch == 'done':
        break

    print("\nEnter numbers one by one. Type 'done' when finished:")

    nums = []
    while True:
        n = input("Enter a number (or 'done'): ")
        if n.lower() == 'done':
            break
        nums.append(int(n))

    if not nums:  
        print("No numbers entered!")
        continue

    if ch == '+':
        print("Result:", arithimatic.add(*nums))  
    elif ch == '-':
        print("Result:", arithimatic.sub(*nums))
    elif ch == '*':
        print("Result:", arithimatic.mul(*nums))
    elif ch == '/':
        if len(nums) != 2:
            print("Division only works with exactly 2 numbers!")
        else:
            print("Result:", arithimatic.div(nums[0], nums[1]))
    else:
        print("Invalid operator!")
