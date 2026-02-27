# Done by Tanliu in 2026/1/21
from check import run_test

def f_00108 ():
    raw = []
    while True:
        try:
            raw.append(input())
        except:
            break
    raw_data = " " # mapping into a 1 dim array
    raw_data = list(map(int,raw_data.join(raw).split()))
    i = 0
    data = {}
    while i < len(raw_data): # map into a square array
        N = raw_data[i]
        data[N] = [raw_data[i+1+j:N+i+1+j] for j in range(0,N**2,N)]
        i += N**2 + 1
    for n in data.keys():
        max_sum = 0

        for i in range(n):        
            #for j in range(i, n):    
            col_sum = [0] * n
            for row in range(i, n):     
                for col in range(n):         
                    col_sum[col] += data[n][row][col]

                current_sum = col_sum[0]
                max_current = col_sum[0]
                for k in range(1, n):
                    current_sum = max(col_sum[k], current_sum + col_sum[k])
                    max_current = max(max_current, current_sum)
                max_sum = max(max_current,max_sum)  

        '''
        for w in range(1,n+1):  # N^4 burtul solusion 
            for h in range(1,n+1):
                for y in range(n-h+1):
                    for x in range(n-w+1): # get rectangle (x,y,x+w,y+h)
                        rect = [sum(data[n][i][x:x+w]) for i in range(y,y+h)]
                        max_sum = max(sum(rect),max_sum)
        '''
        print(max_sum)
    return
run_test("00108",f_00108)