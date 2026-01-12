
N=int(input("몇 단? :"))
N+=1
for i in range(1,N):
    for j in range(0,i):
        print("*",end = "")
    print((" "*(N-i)))
print("")
###
N=int(input("몇 단? :"))
N+=1
for i in range(1,N):
    for j in range(0,i):
        print(" ",end = "")
    print(("*"*(N-i)))
print("")
###
N=int(input("몇 단? :"))
N+=1
for i in range(1,N):
    for j in range(1,N-i):
        print(" ",end ="")
    print("*"*(2*i-1))

top = int(input('몇 층 찍으실껀가요? : '))

for i in range(1,top+1):
    for n in range(1,i+1):
        print('*',end="")
    print()

print()

for i in range(top,0,-1):
    print(' '*(top-i), end= "")
    for n in range(i):
        print('*', end="")
    print()

print()

for i in range(top):
    print(' '*(top-i-1), end="")
    for n in range(1, i*2+2):
        print('*', end="")
    print()