def antinumber(num):
    last=num%10
    if num//10>0:
        first=antinumber(num//10)
        return last*10**len(str(first))+first
    return last
a = int(input("ENTER YOUR NUMBER"))
print(antinumber(a))
def antistring(inp):
    if len(inp)==1:
        return inp
    char=inp[0]
    return antistring(inp[1::])+char
b=input("ENTER YOUR STRING")
print(antistring(b))
def power4(num):
    if num==1:
        return True
    elif num<4:
        return False
    return power4(num/4)
c = int(input("ENTER YOUR NUMBER"))
print(power4(c))