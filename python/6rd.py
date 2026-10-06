'''for i in range(0, 3, 1) :
    print("안녕하세요? for문을 공부 중입니다. ^^")
for _ in range(0, 3, 1) :
    print("안녕하세요? for문을 공부 중입니다. ^^")'''
'''for i in range(1, 101, 2) :
    print("%d "% i, end = " ")     
for i in range(2, 101, 2) :
    print("%d "% i, end = " ")     
i, hap = 0, 0
for i in range(1, 1000, 2):
    hap = hap + i

print("1부터 1000까지의 합계 : %d" % hap)         
for i in range(2, 1000, 2):
    hap = hap + i

print("1부터 1000까지의 합계 : %d" % hap)     
i, dan = 0, 0

dan = int(input("단을 입력하세요 : "))  

for i in range(1 ,10, 1):
    print("%d * %d = %2d" % (dan, i, dan*i))
for i in range(0, 3, 1) :
    for k in range(0, 2, 1) :
        print("파이썬은 꿀잼입니다. ^^(i겂 : %d, k값 : %d)" % (i,k))'''
'''구구단 검사'''
'''i, k= 1,1
for i in range(1, 10, 1) :    
    for k in range(1, 10, 1) :
        print("%d * %d = %2d" % (i, k, i*k) )'''
'''i, hap = 0,0

i = 1
while i < 11:
    hap = hap + i
    i = i + 1

print("1부터 10까지의 합계 : %d" % hap)

while True :
    print("ㅋ", end = " ")'''
'''for i in range(1, 100) :
    print("for 문을 %d 실행했습니다." % i)
    break'''
'''hap = 0
a, b = 0,0

while True :
    a = int(input("더할 것 천 번째 수를 입력하세요.: "))
    if a == 0 :
        break
    b = int(input("더할 두번 째 수를 입력하세요 : "))
    hap = a+ b
    print("%d + %d = %d" % (a, b, hap))

print("0을 입력하여 반복문을 탈출 햇습니다.")'''
'''hap, i = 0,0

for i in range(1, 101):
    if i % 3 == 0 :
        continue

    hap += i

print("1~100의 합계(3의 배수 제외) :%d" % hap)   ''' 
'''i, k= 1,1

for i in range(2, 10, 1) :    
   print("## %d단 ##" % i, end = "\t")
print()

for k in range(1, 10, 1) :    
    for i in range(2, 10, 1) :
        print("%d * %d = %2d" % (k, i, i*k), end = "\t")
    print()

for i in range(9, 1, -1) :    
   print("## %d단 ##" % i, end = "\t")
print()


for k in range(9, 0, -1) :    
    for i in range(9, 1, -1) :
        print("%d * %d = %2d" % (k, i, i*k), end = "\t" )    
    print()'''
for i in range(1, 51):
    print("*" * i)

for i in range(49, 0, -2): 
    print(" " *((51-i) // 2) + "*" * i)

for i in range(3,51, 2): 
    print(" " *((51-i) // 2) + "*" * i)
    


