from check import run_test
'''
fib = [1,2]
while fib[-1] <= 100_000_000:
    fib.append(fib[-1]+fib[-2])
'''
def get_fib_table(max_n):
    a,b = 1,1
    fib_table = []
    while (b <= max_n):
        tmp = a
        a += b
        b = tmp
        fib_table.append(b)
    return fib_table
    
def f_00948 ():
    N = int(input())
    #while True:
    for _ in range(N):
        try:
            n = int(input())
            print(str(n)+" = ",end='')
            fib_table = get_fib_table(100_000_000)
            i=0
            fib_table = fib_table[::-1]
            while n < fib_table[i]: i += 1
            for f in fib_table[i:]:
                if n >= f:
                    print('1',end='')
                    n -= f
                else:
                    print('0',end='')
            print(" (fib)")
            
        except:
            break
    return

run_test("00948",f_00948)    