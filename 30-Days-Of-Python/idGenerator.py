#generates random ids using ascii characters in string module

import string
from random import random, randint
import secrets

def random_character():
    asc = string.ascii_letters
    dig = string.digits
    characters = asc + dig

    return secrets.choice(characters)

def ui():
    print("")
    print('='*50)
    print(f"{'User ID Generator':^50}")
    print('='*50)
    print("")
    print('-'*50)
    dig = int(input("Digit: "))
    num = int(input("Quantity: "))
    print('-'*50)

    ids = list()
    for _ in range(num):
        i = ""
        for _ in range(dig):
            i += random_character()
        ids.append(i)

    print(f"{f'{num} x {dig}-digit IDs':^50}")
    print('-'*50)

    for _ in range(num):
        print(ids.pop())
    del ids
    print('-'*50)
    print("")
    
ui()

    