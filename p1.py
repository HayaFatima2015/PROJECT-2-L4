
n = int(input("Enter a decimal number: "))
original = n

p = 0
t = 1
while t <= n:
    t *= 2
    p += 1
p -= 1 

binary = ""

while p >= 0:
    
    power = 1
    i = 0
    while i < p:
        power *= 2
        i += 1

    if n >= power:
        binary += "1"
        n -= power
    else:
        binary += "0"

    p -= 1

print(f"{original} in binary is {binary}")
