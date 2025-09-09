#연산자


#변수선언

name = '홍길동'
age = 20 #정수형
height = 172.5 #실수형
is_student = True




print('--변수의 타입확인')


print(name,":",type(name))
print(age, ":", type(age))
print(is_student, ":", type(is_student))

x, y, z = 10, 5.5, "Hi"
print(x,y,z)

print(x)
print(y)
print(z)

#타입변환


#문자열 -> 정수
str1 = "123"
i1 = int(str1)  #i1="123"  
print("str1->i1:" , i1, type(i1))

#문자열 - > 실수
str2 = "3.141592"
f1 = float(str2)  #f1 = 3.14
print(f1, type(f1))


str3 = str(f1)
print(str3, type(str3))

i2 = 55
f2 = float(i2)
print(f2, type(f2))

#실수값을 정수로

f3 = 9.99
i3 = int(f3)
print(i3,type(i3))

#문자열 - > 불리언(논리)
str4 = "True"
b1 = bool (str4)

print(b1, type(b1))

i4 = 0
b2=bool(i4)
print(b2, type(b2))

print(bool(1))
print(bool(55))

# 정수 불리언 변환 시 0인경우 false 그 외에은 true

