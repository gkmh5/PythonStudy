#2_loop.py

#반복문

'''
    *기본구조
    for 변수명 in 반복가능객체:     
    
    #반복가능할 객체 : 리스트, 튜플, 세트, 딕셔너리, 문자열, range

    for 변수명 in 반복가능객체:
        반복할 내용

    *range 함수
        range(stop) : 0 부터 stop-1까지 증가하는 숫자들을 생성(시퀀스)
        range(start, stop) : start부터 stop-1까지 1씩 증가하는 시퀀스 생성
        range(start, stop, step) : start부터 stop-1까지 step씩 증가하는 시퀀스 생성



'''

for i in range(1,11):
    print(i,end='')

print()

colors = ["red","blue","cyan"]
for c in colors:
    print(c, end="")



    #while 문

    '''
        기본구조
        while 조건식:
            반복할 내용


    '''
    n=1

    while n<=10:
        print(n, end = "")
        n = n + 1



#while 문을 사용하여 사용자 입력이 exit 인 경우 종료
#그렇지 않을 경우 입력값 출력

'''


while True:
    data = input("단어를 입력하세요 (exit을 입력할 경우 종료):")

    if data == 'exit' : #파이선에서는 문자열의 값 비교 가능!
        print("프로그램종료")
        break

    print(f"입력된값 : {data}")

'''


import random

com=random.randint(1,100)
print(com)



while True:

    data = int(input("1~100까지의 숫자를 입력해주세요"))

    if data == com:
        print("정답입니다")
        break
    else:
        if data>com :
            print("down")
        elif data<com:
            print("up")    
        else:
            print()
            







