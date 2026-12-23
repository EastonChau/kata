from bs4 import BeautifulSoup
import requests
import re
import pprint
import json

"""
Data source for U.S. Presidents timeline and party affiliations.

Source:
    Wikipedia. "List of presidents of the United States." 
    Last modified December 15, 2026. 
    https://wikipedia.org
"""


def getPresidentInfo():
    url = 'https://en.wikipedia.org/wiki/List_of_presidents_of_the_United_States'

    head = {
        "User-Agent": "PythonPractice/1.0"
    }
    response = requests.get(url, headers=head)

    soup = BeautifulSoup(response.content, 'html.parser')

    presidents_info = []

    table = soup.find_all("tr", id=re.compile("^mw"))
    for i, r in enumerate(table[1:]):
        try:
            presidents_info.append({
                "no" : r.find('th').text,
                "name" : re.sub(r"\b\(.*", "", r.find_all('td')[1].text),
                "term" : re.sub(r"\[.*?\]", "", r.find_all('td')[2].text),
                "party" : r.find_all('td')[4].text,
                })
        except:
            pass
    return presidents_info, json.dumps(presidents_info)

def test(presidents_info):
    print(len(presidents_info))
    pprint.pprint(presidents_info)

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

@decorate(header="Introduction", last=0)
def description():
    
    text = "As of 2026, the 47 presidencies of the United States have been held by 45 individuals, of whom Grover Cleveland and Donald Trump served non-consecutive terms (\"List of presidents,\" 2026). This program scrapes president data from Wikipedia."
    text_split = text.split()
    lines = ['']
    i = 0
    for w in text_split:
        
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
    print("Domain name: en.wikipedia.org")
    print("Path: /wiki/List_of_presidents_of_the_United_States")
    print("")
    for l in lines:
        print(l)

@decorate(header="Look Up", last=0)
def query():
    while 1:
        
        print("Enter a number to look up a President (1 - 47 / q)")
        n = input("> ")
        if n == "":
            break
        if int(n) not in range(1,48):
            break
        pre_list = getPresidentInfo()[0]
        for p in pre_list:
            if p['no'] == n:
                print(f"Presidency: {p['no']}")
                print(f"Name: {p['name']}")
                print(f"Term: {p['term']}")
                print(f"Party: {p['party']}")
        print("-"*50)
    

head("Fetch US Presidents from Wikipidia")
description()
query()
print()
