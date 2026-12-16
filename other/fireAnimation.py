import random
import time
import shutil
import copy

def checkTerminalSize():
    lines = 25
    cols = 100
    while True:
        current_size = shutil.get_terminal_size()
        term_wid = current_size.columns
        term_hei = current_size.lines

        if term_hei >= lines and term_wid >= cols:
            break

        print(f"Expand the terminal to at least {cols} width and {lines} height!")
        time.sleep(1)


colors = [
    "\033[48;2;255;247;168m", #0 (#FFF7A8)
    "\033[48;2;255;224;51m",  #1 (#FFE033)
    "\033[48;2;250;192;0m",   #2 (#FAC000)
    "\033[48;2;255;165;0m",   #3 (#FFA500)
    "\033[48;2;255;140;0m",   #4 (#FF8C00)
    "\033[48;2;255;117;0m",   #5 (#FF7500)
    "\033[48;2;252;100;0m",   #6 (#FC6400)
    "\033[48;2;255;85;0m",    #7 (#FF5500)
    "\033[48;2;255;59;0m",    #8 (#FF3B00)
    "\033[48;2;255;36;0m",    #9 (#FF2400)
    "\033[48;2;255;0;0m",     #10 (#FF0000)
    "\033[48;2;233;30;30m",   #11 (#E91E1E)
    "\033[48;2;227;66;52m",   #12 (#E34234)
    "\033[48;2;215;53;2m",    #13 (#D73502)
    "\033[48;2;206;32;41m",   #14 (#CE2029)
    "\033[48;2;194;24;24m",   #15 (#C21818)
    "\033[48;2;182;34;3m",    #16 (#B62203)
    "\033[48;2;139;0;0m",     #17 (#8B0000)
    "\033[48;2;104;0;0m",     #18 (#680000)
    "\033[48;2;74;4;4m",      #19 (#4A0404)
    "\033[48;2;0;0;0m",        #20 (#000000)
    "\033[0m",   #21 reset
    "\033[48;2;200;255;255m" #22
]

RESET = "\033[0m"

frame = [[20 for _ in range(50)]for _ in range(20)]
txtFrame = []

# for i in range(100): 
#     for j in range(100):
#         bg = colors[lt_frame[i][j]]
#         print(f"{bg} {RESET}", flush=True, end="")

def printFrame(ls, content=" "):
    for i in range(19, -1, -1):
        for j in range(50):
            colorI = 21 if (ls[i][j] > 19 and not ls[i][j] == 22) else ls[i][j]
            bg = colors[colorI]
            print(f"{bg}{content:<2}{RESET}", end="")
            
        print()
        
    time.sleep(0.1)

def updateLs():
    global frame

    for i in range(19):
        
        i1 = 19 - i

        for j in range(50):
            if (frame[i1-1][j] + 1) != 22:
                colorDown = 1
            else:
                colorDown = 0
            frame[i1][j] = frame[i1-1][j] + colorDown
    
    for i in range(50):
        ranColor = random.randint(0, 3)
        frame[0][i] = ranColor

    for i in range(1, 20): #swift left
        firstPix = 0
        for j in range(50):
            if j == 0:
                firstPix = frame[i][j]
                frame[i][j] = frame[i][j+1]
            elif j==49:
                frame[i][j] = firstPix
            else:
                frame[i][j] = frame[i][j+1]

def cleanFrame():
    print("\033[1A\033[2K" * 20, end="")


def txt():
    def put20(y, x):

        txtFrame[y][x] = 22

    global txtFrame

    txtFrame = copy.deepcopy(frame)
    # m
    y1, y2 = 11, 16
    x1, x2 = 2, 7
    for y in range(y1, y2):
        for x in range(x1, x2, 2):
            put20(y,x)
    for x in range(x1, x2):
        put20(y2, x)
    # e
  
    x1, x2 = 8, 16
    for y in range(y1, y2, 2):
        for x in range(x1, x2):
            put20(y,x)

    for y in range(y1, y2):
        put20(y, x1)

    # r

    x1, x2 = 19, 25
    for y in (13,y2):
        for x in range(x1, x2):
            put20(y,x)
    put20(15, 24)
    put20(14, 24)
    for y in range(y1, y2):
        put20(y, x1)
    put20(12, 22)
    put20(11, 23)


    x1, x2 = 19+8, 25 +8
    for y in (13,y2):
        for x in range(x1, x2):
            put20(y,x)
    put20(15, 24+8)
    put20(14, 24+8)
    for y in range(y1, y2):
        put20(y, x1)
    put20(12, 22+8)
    put20(11, 23+8)

    x1, x2 = 37, 44
    need = x1
    for y in range(y2, y2 - 4, -1):
        for x in range(x1, x1+4):
            if need == x:
                put20(y,x)
                need += 1
                break

    x1, x2 = 37 + 4, 44 + 4
    need = x1
    for y in range(y2-2, y2+1):
        for x in range(x1, x1+4):
            if need == x:
                put20(y,x)
                need += 1
                break
    put20(y1, 40)
    put20(y1 + 1, 40)

    # x
    y1, y2 = 1, 9
    x1, x2 = 7, 15
    need = x1
    for y in range(y1, y2):
        for x in range(x1, x2):
            if need == x:
                put20(y,x)
                need += 1
                break

    x1, x2 = 7, 15
    need = x1
    for y in range(y2, y1, -1):
        for x in range(x1, x2):
            if need == x:
                put20(y,x)
                need += 1
                break
    #m
    x1, x2 = 18, 30
    for y in range(y1, y2):
        for x in (x1, ((x1 + x2) //2), x2):
            put20(y,x)
    
    for x in range(x1, x2):
        put20(y2, x)

    #a
    x1, x2 = 33, 38
    for y in range(y1, y2):
        for x in (x1,x2):
            put20(y,x)
    
    for x in range(x1, x2):
        put20(y2 - 5, x)

    for x in range(x1 +1, x2):
        put20(y2, x)
    # s
    x1, x2 = 40, 58
    need = x1
    for y in range(y1 + 5, y1 + 9):
        for x in range(x1, x1 + 4):
            if need == x:
                put20(y, x)
                need += 1
                break

    x1, x2 = 40, 48
    need = x1 + 5
    for y in range(y1 , y1 + 4):
        for x in range(x1 + 5, x1 + 9):
            if need == x:
                put20(y, x)
                need += 1
                break
    for x in range(x1 + 1, x2):
        put20(5, x)

    for x in range(x2-4, x2-1):
        put20(y2, x)

    for x in range(x2-6, x2-3):
        put20(y1, x)


checkTerminalSize()
printFrame(frame)
changeT = 0
while 1:
    
    
    updateLs()
    txt()
    cleanFrame()
    if changeT == 30:
        printFrame(txtFrame)
    else:
        printFrame(frame)
        changeT +=1
    
    


