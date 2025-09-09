#문자열

# 리스트 배열
# 특징 ===중복허용, 순서 유지, 가변(수정0)

fruits = ["사과","배","딸기","복숭아"]

# 인덱싱
print("첫번째 과일 :", fruits[0])
print("첫번째 과일 :", fruits[-1])  #리스트끝부터 접근

#슬라이싱
print("두번째와, 세번째 과일 :" , fruits[1:3])


#리스트에 데이터 추가

fruits.append("무화과")

print(fruits)

fruits.insert(3, "두리안")  #인덱스를 지정해서 넣어주는 방법

print(fruits)

fruits.extend(["메론","수박"]) #또 다른 리스트 데이터를 끝에 추가
print(fruits)


#데이터 삭제 remove, pop

fruits.pop()  #리스트 끝의 데이터를 삭제
print(fruits)
item = fruits.pop()
print(item)



fruits.remove("두리안")
print(fruits)



#정렬하는 메소드
num = [5, 3, 9, 1]


num.sort()

print(num)

num.reverse()
print(num)


words = ["apple", "banana", "cat"]
words.sort(key=len, reverse=True)
print(words)



