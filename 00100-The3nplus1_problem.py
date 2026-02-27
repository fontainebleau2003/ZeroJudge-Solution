# Done by Tanliu in 2026/1/19
from check import run_test

def f (n):
    i = 1
    while n != 1:
        n = n//2 if (n&1==0) else 3*n+1
        i+=1
    return i
    
def f_00100 ():
    pairs = []
    
    while True:
        try:
            i,j = map(int,input().split())
            pairs.append((i,j))
        except (EOFError ,ValueError) as e:
            break
        
    for i,j in pairs:
        start = min(i,j)
        end = max(i,j)
        for n in range(start,end+1):
            cycle = list(map(f,range(start,end+1)))
        print(f"{i} {j} {max(cycle)}")
        
    return

run_test("00100", f_00100)