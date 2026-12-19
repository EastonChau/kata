import requests
import re
from pathlib import Path


def checkStopword(w):
    wl = w.lower()
    return True if wl in ('i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you', "you're", "you've", "you'll", "you'd", 'your', 'yours', 'yourself', 'yourselves', 'he', 'him', 'his', 'himself', 'she', "she's", 'her', 'hers', 'herself', 'it', "it's", 'its', 'itself', 'they', 'them', 'their', 'theirs', 'themselves', 'what', 'which', 'who', 'whom', 'this', 'that', "that'll", 'these', 'those', 'am', 'is', 'are', 'was', 'were', 'be', 'been', 'being', 'have', 'has', 'had', 'having', 'do', 'does', 'did', 'doing', 'a', 'an', 'the', 'and', 'but', 'if', 'or', 'because', 'as', 'until', 'while', 'of', 'at', 'by', 'for', 'with', 'about', 'against', 'between', 'into', 'through', 'during', 'before', 'after', 'above', 'below', 'to', 'from', 'up','down', 'in', 'out', 'on', 'off', 'over', 'under', 'again', 'further', 'then', 'once', 'here', 'there', 'when', 'where', 'why', 'how', 'all', 'any', 'both', 'each', 'few', 'more', 'most', 'other', 'some', 'such', 'no', 'nor', 'not', 'only', 'own', 'same', 'so', 'than', 'too', 'very', 's', 't', 'can', 'will', 'just', 'don', "don't", 'should', "should've", 'now', 'd', 'll', 'm', 'o', 're', 've', 'y', 'ain', 'aren', "aren't", 'couldn', "couldn't", 'didn', "didn't", 'doesn', "doesn't", 'hadn', "hadn't", 'hasn', "hasn't", 'haven', "haven't", 'isn', "isn't", 'ma', 'mightn', "mightn't", 'mustn', "mustn't", 'needn', "needn't", 'shan', "shan't", 'shouldn', "shouldn't", 'wasn', "wasn't", 'weren', "weren't", 'won', "won't", 'wouldn', "wouldn't") else False

def printHead(txt):
    print("")
    print('='*70)
    print(f"{txt:^70}")
    print('='*70)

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

def cleanStopword(path):
    ls = []
    with open(path, 'r') as f:
        for l in f.read().splitlines():
            lineCleaned = l
            for w in l.split():
                if checkStopword(w):
                    lineCleaned = re.sub(rf'\b{re.escape(w)}\b', 'STOPWORDwordstop', lineCleaned, flags=re.I)
            ls.append(lineCleaned)

    return ls

def findCommonWord(ls):
    wcd = {} #word count dictionary
    wordCompile = re.compile(r"(?<!\w)(?!-)[\w#.+'-]+(?<![.,])(?!\w)", re.I)
    for s in ls:
        words = wordCompile.findall(s.lower())
        for w in words:
            wcd[w] = wcd.get(w, 0) + 1
    wcl = list(wcd.items())
    des_wcl = sorted(wcl, key=lambda x: x[1], reverse=True)
    return des_wcl[:4]
    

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

printHead("Save 4 Speech Files")

print("Source: github.com/Asabeneh/30-Days-Of-Python/")
print("4 speech files will be saved locally")
print("Folder path (leave blank for Desktop): ")
path = input("> ")
path = Path.home() / "Desktop" if not path else Path(path)

for n in ("obama", "michelle", "donald", "medlina"):
    url = getUrl(n)
    txt = getText(url)
    saveFile(txt, f'{getFileName(n)}', path)
    print(f'{path}/{getFileName(n)} is saved.')
print()
print("The following are the summary.")
print()
for n in ("obama", "michelle", "donald", "medlina"):
    fileName = getFileName(n)
    filePath = path / fileName
    print(f'File: {fileName}')
    w, l = countWordLine(filePath)
    print(f'Words: {w}')
    print(f'Lines: {l}')
    cleaned = cleanStopword(filePath)
    print(f'Most common words(n): {findCommonWord(cleaned)[1][0]}({findCommonWord(cleaned)[1][1]}), {findCommonWord(cleaned)[2][0]}({findCommonWord(cleaned)[2][1]}), {findCommonWord(cleaned)[3][0]}({findCommonWord(cleaned)[3][1]})')
    print(f'{n.capitalize()} said in the first line:')
    print70Width(reader(path/getFileName(n),'first').split())
    if n != "medlina":
        print()
        
print("-"*70)
print()
    






