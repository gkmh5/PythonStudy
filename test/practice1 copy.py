# practice1.py

print(" 1. 이름, 성별, 나이, 키 입력받아 출력")
#  * 출력 형식 : 이름: xxx, 성별: xx, 나이: xx, 키: xx.xxcm
print()


name="홍길동"
sex= "남"
age= 22 
hight=170 

user1 = f"이름 : {name}, 성별 : {sex}, 나이 : {age}, 키 : {hight}cm"
print(user1)

print(" 2. 두 정수 입력받아 합, 차, 곱, 몫, 나머지 계산 후 출력")

n1 = 15
n2 = 7

print("n1+ n2 =", n1+n2 )
print("n1- n2 =", n1-n2 )
print("n1* n2 =", n1*n2 )
print("n1/ n2 =", n1//n2 )
print("n1/ n2 나머지=", n1%n2 )

print("3. 영어 문자열 입력받아 앞 세 글자 출력")
w="helloworld"
print(w[0:3])


print("4. 실수 2개 입력받아 합, 차, 곱, 나누기 출력")

n1 = 15.3
n2 = 5.4

print("n1+ n2 =", n1+n2 )
print("n1- n2 =", n1-n2 )
print("n1* n2 =", n1*n2 )
print("n1/ n2 =", n1//n2 )



print(" 5. 두 수 입력받아 제곱과 제곱근 계산")

n1 = 16
n2 = 4
print("제곱", n2**2==n1 )
print("n2는 n1의 제곱근이다 ")

print(" 6. 문자열 입력받아 대문자/소문자/글자 수 출력")





print("7. 좋아하는 음식 3개 입력받아 리스트처럼 저장 후 출력")




food = ["짜장면","떡볶이","김밥"]

print("좋아하는 음식 리스트:" )
print("좋아하는 음식 리스트:" ,food[0:])
print("첫 번째 음식:",)
print("첫 번째 음식:",food[0] )

print("마지막 음식:" )
print("마지막 음식:" ,food[-1])
print("오름차순 정렬 : " )
food.sort()
print(food)
print("내림차순 정렬 : " )
food.reverse()
print(food)
print()



print("8. 세 개의 숫자 입력받아 합과 평균 계산 후 출력")
e1=34
e2=56
e3=77
e4=e1+e2+e3

print("합",e4)
print("평균", (e4/3))


print(" 9. 문자열 입력받아 앞 3글자 + 뒤 2글자 합쳐서 출력")
w1 = "verybulesky"
print(w1[0:3])  
print(w1[-2:])

print(w1[0:3],w1[-2:])  



print(" 10. 문자열 입력받아 대문자로 변환 후, 앞 5글자만 출력")
w1 = "verybulesky"
print(w1.upper()[0:5])



