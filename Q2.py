import numpy as np

def best_initial_int(n=1000000):
    db = {1:1}
    best_guess = 1
    best_steps = 1
    for i in range(2, n+1):
        db[i] = number_of_steps(i, db)
        if db[i] > best_steps:
            best_guess = i
            best_steps = db[i]
    return best_guess, best_steps, db

def number_of_steps(number, db):
    steps = 0
    while True:
        if number in db.keys():
            steps += db[number]
            break
        if number % 2 == 0:
            number //= 2
        else:
            number = 3 * number + 1
        steps += 1
    return steps
if __name__ == "__main__":
    best_number, max_steps, _ = best_initial_int()
    print(f"The best initial integer is {best_number} with {max_steps} steps.")