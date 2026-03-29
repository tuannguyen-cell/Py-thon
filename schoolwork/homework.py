encode = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def xoay(x:int,y:int):
    return encode[(x+y)%26]
for _ in range(int(input())):
    s = input()
    sum1 = 0
    sum2 = 0
    lenhalfs = int(len(s)/2)
    for i in range(0,lenhalfs):
        sum1 +=ord(s[i])-ord("A")
    for i in range(lenhalfs,len(s)):
        sum2 +=ord(s[i])-ord("A")
    code = []
    for i in range(0, lenhalfs):
        code.append(xoay(ord(s[i])-ord("A"),sum1))
    for i in range(lenhalfs,len(s)):
        code.append(xoay(ord(s[i])-ord("A"),sum2))
    for i in range(0,lenhalfs):
        print(xoay(ord(code[i])-ord("A"),ord(code[i+lenhalfs])-ord("A")), end="")
    print()
    
