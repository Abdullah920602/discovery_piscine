#!/usr/bin/env python
n1=int(input("Enter the first number: "))
n2=int(input("Enter the second number: "))
m=n1*n2
print(f"{n1} x {n2} = {m}")
if m>0:
  print("The result is positive.")
elif m<0:
  print("The result is negative.")
else:
  print("The result is positive and negative.")
