print("enter marks obtained in 4 subjects:")
math=int(input("maths :"))
english=int(input("english :"))
urdu=int(input("urdu: "))
history=int(input("history: "))
sum=math+english+urdu+history
print("sum of all subjects =", sum)
perc=(sum/400)*100
print(end="percentage mark =")
print(perc)