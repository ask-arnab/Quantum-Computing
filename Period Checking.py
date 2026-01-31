import math as mt
import pandas as pd
x=int(input('Enter a Number'))
b=int(input('Enter base'))
i=1
rows=[]
count=0
while True:
    R=((b*i)%x)
    count=count+1
    I=format(int(i), 'b')
    r=format(int(R), 'b')
    rows.append([f"U|{i}>=|{R}mod({x})>", f"U|{I}>=|{r}>"])
    if(R==1):
        break
    else:
        i=R
heads=['Decimal', 'Binary']
df=pd.DataFrame(rows,columns=heads)
print(df)
print(f"Period={count}")

#two numbers
n1=(b**(count/2)+1);
n2=(b**(count/2)-1);
import math;
def gcd(x,y):
    while y:
        x, y = y, x % y
    return x
print("prime factors are\n")
print(gcd(n1,x))
print(gcd(n2,x))
