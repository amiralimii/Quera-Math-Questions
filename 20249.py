a,m=map(int,input( ).split(" "))
p=list(map(int,input( ).split( )))
while True:
    if sum(p)%m==0:
        count=a-(sum(p)//m)
        break
    else:
        count=a-(sum(p)//m)
        count-=1
        break
print(count)
