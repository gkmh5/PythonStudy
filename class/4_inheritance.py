#4_inheritance

#상속 부모클래스의 속성 메소드들을 새로 정의하지 않고 사용할수 있는 기술

#Animal 클래스 정의

class Animal:
    def eat(self):
        print("간식을 먹습니다")

    def speak(self):
        print("소리를 냅니다")

    def play_ball(self):
        print("공을 가지고 놀기!")



class Dog(Animal):
    # def eat(self):
    #     print("간식을 먹습니다")

    def speak(self):
         print("멍!멍")

    def play_ball(self):
        print("공물기!")        


#dog 클래스 생성


    speak()

d= Dog()
d.play_ball()
d.speak() 