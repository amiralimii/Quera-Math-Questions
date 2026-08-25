t=int(input( ))
a,b=0,1
lines=[]
for i in range(0,t+1):
    lines.append(b)
    a,b=b,a+b
for i in range(1,t+1):
    if i in lines:
        print("+",end="")
    else:
        print("-",end="")
