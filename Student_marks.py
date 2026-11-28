a=int(input("enter mark of python"))
b=int(input("enter mark of Mathematics"))
c=int(input("enter mark of chemistry"))
s=a+b+c/3
m=a+b+c
print("total mark is",m)
print("average mark is",s)
if s>=80:
    print("grade A")
elif s>=60 and s<80:
    print("grade B")
else:
    print("grade C")
