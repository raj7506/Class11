n = int(input("Enter a number: "))
# Intilazie sum
sum = 0
temp = n
while temp>0:
    digit = temp%10
    sum = sum + digit ** 3
#temp=temp//10
    temp = temp//10
print(sum)
if n==sum:
    print(n,"is an armstrong number")
else:
    print(n,"is not an armstrong number")