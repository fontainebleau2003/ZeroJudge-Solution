# Done by Tanliu in 2026/1/20
from check import run_test

def lcs (S,R,n):
    dp = [[0] * (n+1) for _ in range(n+1)]
    for i in range(1, n+1):
        for j in range(1, n+1):
            if S[i]==R[j]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[n][n]
# 2 3 1 4 6 8 10 9 5 7 
def f_00111 ():
    n = int(input())
    line = list(map(int, input().split()))
    line.insert(0, 0)
    target = line[:]
    for i, l in enumerate(line):
        target[l] = i
    print(target)
    while True:
        try:
            line = list(map(int, input().split()))
            line.insert(0, 0)
            ans = line[:]
            
            for i, l in enumerate(line):
                ans[l] = i
            #print(target)
            print(lcs(target,ans,n))
        except:
            break
        #print(sum([int(student[i] == ans[i]) for i in range(n)]))
        #print(sum(map(lambda s,a : int(s==a),student, ans)))
    return

if __name__ == "__main__":
    run_test("00111",f_00111)
    #run_test("00111",test)
