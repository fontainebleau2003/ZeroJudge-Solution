from check import run_test

table = [ "``", "''" ]
def f_00272 ():
    flag = 0  
    while True:
        try:
            line = input()
            for c in line:
                if c == '"':
                    print(table[flag],end='')
                    flag = (flag+1)&1
                else:
                    print(c,end='')
            print()
        except EOFError:
            break
    return
'''
    if flag == 1:
        if ord(c) == 34:
            print(chr(39)+chr(39),end ='')
        elif ord(c) == 39:
            print(chr(39),end ='')
        else:
            print(c,end='')
        flag = 0
    elif flag == 0:
        if ord(c) == 34:
            print(chr(96)+chr(96),end ='')
            
        elif ord(c) == 39:
            print(chr(96),end ='')
        else:
            print(c,end='')
        flag = 1
'''
run_test("00272",f_00272)