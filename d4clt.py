def max_after(n):
    arr = [-n] + [1]*n
    current = best = arr[0]
    for x in arr[1:]:
        if current <0: current =x
        else: current += x
        if current > best: best = current
    return best

n = int(input("Enter a number: "))
guess = input(f"what is the max after of {n}?: ")
print(f"Max after = {max_after(n)}, your guess: {guess}")