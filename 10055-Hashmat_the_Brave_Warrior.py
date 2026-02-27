from check import run_test
def f_10055 ():
    while True:
        try:
            a,b = map(int,input().split())
            ans = a-b
            print((-1)*ans if ans < 0 else ans)
        except:
            break
run_test(10055,f_10055)