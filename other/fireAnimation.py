import random
import time
import shutil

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
    "\033[0m"
]

RESET = "\033[0m"

frame = [[20 for _ in range(50)]for _ in range(20)]

# for i in range(100): 
#     for j in range(100):
#         bg = colors[lt_frame[i][j]]
#         print(f"{bg} {RESET}", flush=True, end="")

def printFrame(ls, content=" "):
    for i in range(19, -1, -1):
        for j in range(50):
            colorI = 21 if ls[i][j] > 19 else ls[i][j]
            bg = colors[colorI]
            print(f"{bg}{content:<2}{RESET}", end="")
            
        print()
        
    time.sleep(0.1)

def updateLs():
    for i in range(19):
        colorDown = 1
        i1 = 19 - i

        for j in range(50):
            frame[i1][j] = frame[i1-1][j] + colorDown
    
    for i in range(50):
        ranColor = random.randint(0, 3)
        frame[0][i] = ranColor

def cleanFrame():
    print("\033[1A\033[2K" * 20, end="")


# def txt():
#     c = 20
#     for i in range(4,12):
#         for j in range(2, 8):
#             if j % 2 == 0: 
#                 j += 1
#             frame[i][j] = c


checkTerminalSize()
printFrame(frame)

while 1:
    updateLs()
    #txt()
    cleanFrame()
    printFrame(frame)


    
    

    
    


