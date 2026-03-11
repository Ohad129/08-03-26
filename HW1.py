import random

def num_input_validation() -> int:
    while True:
        try:
            num = int(input("enter number "))
            return num
        except ValueError or ZeroDivisionError as e:
            print(f'invalid {e}')


def get_lucky_numbers(amount: int) -> tuple[int]:
    # enter number to the func, it will return random numbers between 1 and 100
    lst: list = []
    for i in range(amount):
        num: int = random.randint(1, 100)
        lst.append(num)
    return tuple(lst)

def input_until_lucky(lucky_numbers: tuple):
    # enter a tuple and a game of guesses will start
    cnt: int = 0
    while True:
        print("try to guess one of the numbers ")
        guess: int = num_input_validation()
        cnt += 1
        if guess in lucky_numbers:
            print("correct guess well done!")
            print("the number of guesses is:", guess)
            break
        else:
            print('wrong guess, try again')

num: int = num_input_validation()
luck = get_lucky_numbers(num)
# print(luck)
input_until_lucky(luck)

