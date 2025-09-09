# practice1.py

#1. 조건문

'''
if 문 구조

if 조건식:
조건을 만족하는 경우 실행할 내용

elif 조건식2:
    조건을 만족하지 않고, 조건2를 만족하는 경우 실행할 내용

else 
    모든조건을 만족하지 않는 경우 실행할 내용    

'''
'''
# 숫자를 입력받아 짝수/홀수 판별
n1=int(input("첫번째 숫자 :"))

if n1%2==0:
    print("짝수입니다")
else:
    print("홀수입니다")

'''

#나이를 입력받아 성인 여부 출력(19세이상을 성인으로 판단)
'''
age = int(input("나이를 입력해주세요 :"))

if age>=19:
    print(f"{age}성인입니다")
else:
    print(f"{age}세는 미성년입니다")


if age >=0:



else:
    print()

'''

#가위바위보 게임 (단판)

'''
사용자에게 가위바위보중에 하나를 입력받고
컴퓨터는 랜덤하게 하나를 선택한다----랜덤값 추춸
두개의 값을 비교하여 승패를 결정

승)사용자: 가위, 컴퓨터 : 보
사용자 : 바위, 컴퓨터 : 가위
사용자 보, 컴퓨터 바위
패) 승의 반대 상황
비김) 같은 경우


랜덤값 추출 : random 모듈 사용
    => 모듈 ; 미리 만들어져 있는 기능 (파일)

    import random 추가해야함

random.random() : 0이상 1 미만의 실수값을 준다
math.random( )유사

random.randint(start, end) : start이상 end 미만의 정수(random유사)
random.choice(시퀀스) : 시퀀스(리스트, 문자열 등)에서 임의의 요소(데이터) 선택

'''
'''
import random


#1=가위, 2=바위, 3=보
rps = ["가위", "바위", "보"]

user = input("가위, 바위, 보 중 하나만 선택 :")

if rps.index(user) >=0:    #가위바위보 중 선택한 경우
    computer = random.choice(rps)
    print(f"사용자 :  {user}\t 컴퓨터 : {computer}      ")


    if user == computer:
        print("비겼습니다")
    elif user == "가위" and computer == "보" or \
        user == "바위" and computer == "가위" or\
        user == "보" and computer == "바위":
        print("이겼습니다")
    else:
        print("졌습니다")

'''
import random

rps = ["가위", "바위", "보"]

win_case=[("가위","보"),("바위","가위"),("보","바위")]


user = input("가위, 바위, 보 중 하나만 선택 :")


if user in rps:
    computer = random.choice(rps)
    i=1
    for (i, i=<3, i=i+1):
    if i ==3:
        print("첫번째")    
        
            if user == computer:
                print("비겼습니다!")
            elif (user, computer) in win_case:
                print("이겼습니다!!")
            else:
                print("졌습니다 ")
else:
    print("잘못입력했습니다...")        


if user in rps:
    computer = random.choice(rps)


    if user == computer:
        print("비겼습니다!")
    elif (user, computer) in win_case:
        print("이겼습니다!!")
    else:
        print("졌습니다 ")
else:
    print("잘못입력했습니다...")   

 
if user in rps:
    computer = random.choice(rps)


    if user == computer:
        print("비겼습니다!")
    elif (user, computer) in win_case:
        print("이겼습니다!!")
    else:
        print("졌습니다 ")
else:
    print("잘못입력했습니다...")      