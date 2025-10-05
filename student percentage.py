print('Enter Marks obtained in 4 subjects:')
math=int(input('Maths:'))
eng=int(input('English:'))
sci=int(input('Science:'))
hin=int(input('Hindi:'))

sum= math+eng+sci+hin
print('sum of all subjects:',sum)
perc=(sum/400)*100

print(end='Percentage Marks=')
print(perc,'%')