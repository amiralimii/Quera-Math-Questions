s=input( )
nums=s.split(" ")
a=int(nums[0])
b=int(nums[1])
c=int(nums[2])
if  a>0 and b>0 and c>0 and a+b+c==180:
    print("Yes")
else:
    print("No")
