from check import run_test

def f_10041():
    n = int(input())
    while True:
        try:
            line = list(map(int,input().split()))
            r = line.pop(0)
            line = sorted(line)
            total=0
            mid = r//2
            for i in range(r):
                total += abs(line[mid] - line[i])
            print(total)
        except:
            break

run_test(10041,f_10041)    