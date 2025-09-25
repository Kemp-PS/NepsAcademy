# https://neps.academy/br/exercise/2

def printResponse(n1, n2, n3):
    print(n1)
    print(n2)
    print(n3)
#end

t1, t2, t3 = [int(input()), int(input()), int(input())]

if (t1 < t2 and t1 < t3):

    if (t2 < t3):
        printResponse(1, 2, 3)
    else:
        printResponse(1, 3, 2)

elif (t2 < t1 and t2 < t3):

    if (t1 < t3):
        printResponse(2, 1, 3)
    else:
        printResponse(2, 3, 1)

elif (t3 < t1 and t3 < t2):
    
    if (t1 < t2):
        printResponse(3, 1, 2)
    else:
        printResponse(3, 2, 1)

else:
    printResponse(0, 0, 0)