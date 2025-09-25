# https://neps.academy/br/exercise/3

from math import gcd

def valid(n, x):
    return (gcd(n, x) == 1)
#end

n, m = [int(i) for i in input().split(" ")]

x = m

while (not valid(n, x)):
    x -= 1

print(x)