import requests
import re
from pathlib import Path

def printHead(txt):
    print("")
    print('='*70)
    print(f"{txt:^70}")
    print('='*70)
    print("")
    print('-'*70)

def decorate(header="", last=0):
    def actual_decorator(func):
        def wrap(*args, **kwargs):
            print(f'{header:^70}')
            print("-"*70)
            result = func()
            print("-"*70)
            if last == 1:
                print()
            return result
        return wrap
    return actual_decorator

def getUrl(name):
    prefix = 'https://raw.githubusercontent.com/Asabeneh/30-Days-Of-Python/master/data/'

    keys = ("obama", "michelle", "donald", "medlina")
    values = ["obama_speech.txt", "michelle_obama_speech.txt", "donald_speech.txt", "melina_trump_speech.txt"]
    url_dic = {k: prefix + v for k, v in zip(keys, values)}
    
    return url_dic[name]

def getText(url):
    response = requests.get(url)
    response.encoding = "utf-8"
    return response.text

def getFileName(n):
    keys = ("obama", "michelle", "donald", "medlina")
    values = ["obama_speech.txt", "michelle_obama_speech.txt", "donald_speech.txt", "melina_trump_speech.txt"]
    dic = {k: v for k, v in zip(keys, values)}
    return dic[n]

def saveFile(txt, fileName, localPath=Path.home() / "Desktop"): #change for different paths
    with open(localPath / fileName, 'w') as f:
        f.write(txt)

def reader(path, mod):
    with open(path) as f:
        needed = ''
        if mod == 'first':
            needed = f.readline()
    
    return needed

def countWordLine(path):
    wc = 0 # word count
    lc = 0 # line count
    with open(path, 'r') as f:
        
        for l in f.read().splitlines():
            wc += len(re.findall(r"\b\w+\b", l))
            lc += 1

    return wc, lc


#print(reader('./Desktop/obama.txt', 'first'))
#print(countWordLine('./Desktop/obama.txt'))

def print70Width(ls) -> None:
    lines = ['']
    i = 0
    for w in ls:
        
        if lines == ['']:
            lines[i] += w
        elif len(lines[i]) + len(w) + 1 <= 70:
            lines[i] += f' {w}'
        else:
            lines.append("")
            i += 1
            if len(lines[i-1]) == 70:
                lines[i] += " "
            lines[i] += w

    for l in lines:
        print(l)


path = ""

@decorate(header="Save Files", last=0)
def inputPath():
    print("Source: github.com/Asabeneh/30-Days-Of-Python/")
    print("4 speech files will be saved locally")
    global path
    print("Folder path (leave blank for Desktop): ")
    path = input("> ")
    path = Path.home() / "Desktop" if not path else Path(path)

    for n in ("obama", "michelle", "donald", "medlina"):
        url = getUrl(n)
        txt = getText(url)
        saveFile(txt, f'{getFileName(n)}', path)
        print(f'{path}/{getFileName(n)} is saved.')
    print()
    print("The following are files' word counts, line counts & first lines.")
    print()
    for n in ("obama", "michelle", "donald", "medlina"):
        fileName = getFileName(n)
        print(f'File: {fileName}')
        w, l = countWordLine(path / fileName)
        print(f'Words: {w}')
        print(f'Lines: {l}')
        print(f'{n.capitalize()} said:')
        print70Width(reader(path/getFileName(n),'first').split())
        print()
    
    



printHead("speechTool")
inputPath()

