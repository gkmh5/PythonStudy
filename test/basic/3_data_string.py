#문자열

#문자열 데이터 표현 : 큰따옴표 작은 따옴표

s1 = "하늘색" # 색상
s2 = "sky blue"  #s1

print(s1, s2)


#삼중따옴표
s3 = '''오늘 점심은 
맛있었다
그래서 배부르다.
'''

print(s3)

s4 = "Hello\nworld\npython"

print(s4)

#형식지정
name='홍길동'
age=20
s5 = f"내 이름은 {name} 이고, 나이는 {age}살 입니다"
print(s5)


#문자열 반복

s6 = "happy"
print(s6*20)
print("-"*30)

#문자열 인덱싱

print(s6[0])
print(s6[-1])


#슬라이싱-> 인덱스로 부분 추출

print(s6[0:4])  #s6문자 0인덱스부터 3번 인덱스까지 추출




#문자열 관련 메소드
print("길이 :", len(s6))


print("대문자로 변환 :", s6.upper()) #*java 문자열.touppercase()
print("소문자로 변환 :", s6.lower())        #*java 문자열.tolowercase()

print("값을 변경", s6.replace('pp','xx'))
print(s6.find('y'))