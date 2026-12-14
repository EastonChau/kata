# practice of using Regular Expressions and function wrappers

import re
import keyword
from pprint import pprint
import math
import shutil

# 1. What is the most frequent word in the following paragraph?

def head(txt):
    print("")
    print('='*50)
    print(f"{txt:^50}")
    print('='*50)
    print("")
    print('-'*50)

def decorate(header="", last=0):
    def actual_decorator(func):
        def wrap(*args, **kwargs):
            print(f'{header:^50}')
            print("-"*50)
            result = func()
            print("-"*50)
            if last == 1:
                print()
            return result
        return wrap
    return actual_decorator

def print50Width(ls) -> None:
    lines = ['']
    i = 0
    for w in ls:
        
        if lines == ['']:
            lines[i] += w
        elif len(lines[i]) + len(w) + 1 <= 50:
            lines[i] += f' {w}'
        else:
            lines.append("")
            i += 1
            if len(lines[i-1]) == 50:
                lines[i] += " "
            lines[i] += w

    for l in lines:
        print(l)


@decorate(header="1. Word Count", last=0)
def wordCount():
    
    print("Enter a paragraph to count each word's occurrence.")
    print("Leave blank to use the default sample.")
    print()

    para = input("Paragraph: ")
    
    width = shutil.get_terminal_size().columns
    total_len = len("Paragraph: ") + len(para)
    rows = max(1, math.ceil(total_len / width))
    print(f"\033[{rows}F\033[J", end="", flush=True)
    
    paragraph = para if para else 'I love teaching. If you do not love teaching what else can you love. I love Python if you do not love something which can give you all the capabilities to develop an application what else can you love.'
    
    print(f"Paragraph: ")
    print50Width(paragraph.split())

    word_count = [(w , len(re.findall(rf'\b{re.escape(w)}\b', paragraph, re.I))) for w in re.sub(r'[,.?!]', '', paragraph.lower()).split() ]

    word_count = list(set(word_count))

    desc_word_count = sorted(word_count, key=lambda x: x[1], reverse=True)
    print("")
    print("Word counts:")
    pprint(desc_word_count)

# 2. The position of some particles on the horizontal x-axis are -12, -4, -3 and -1 in the negative direction, 0 at origin, 4 and 8 in the positive direction. Extract these numbers from this whole text and find the distance between the two furthest particles.
@decorate(header="2. Distance between Furthest Points", last=0)
def furthestPoint():
    print50Width("Enter integers, negative or postive, to find the distance between the furthest".split())
    print("Leave blank at first to use the default sample")
    print("Leave blank to finish entering")
    print()

    points = ['-12', '-4', '-3', '-1', '0', '4', '8']
    userInput = 0
    while 1:
        number = input("Number: ")
        print("\033[F\033[K", end="")

        if not userInput and not number:
            break
        if not userInput and number:
            points = []
            userInput = 1
        elif not number:
            break
        points.append(number)

    sorted_points = sorted([int(p) for p in points])
    print(f"Points: {sorted_points}")
    print(f"Distance: {sorted_points[-1] - sorted_points[0]}")

# 3. Write a pattern which identifies if a string is a valid python variable
# Rules for a Valid Python Variable Name:
# Starts with a letter or an underscore
# Remaining characters can only be letters, digits or underscores
# Cannot be a Python reserved keyword
@decorate(header="3. Valid Variable Name", last=1)
def variableName():

    print50Width("Enter variable names to check their validity under Python rules".split())
    txt = input('Name: ')
    
    if (bool(re.match(r'^[a-zA-Z_][a-zA-Z0-9_]*$', txt, re.I))) and not (keyword.iskeyword(txt)):
        print("Result: Valid")
    else:
        print("Result: Invalid")


head("Regex Practice")
wordCount()
furthestPoint()
variableName()

