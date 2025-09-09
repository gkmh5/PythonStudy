#3_encapsulation.py

#캡슐화
#객체의 속성을 외부에서 직접 접근하지 못하도록 보호하고(정보은닉)
#getter/setter 등과 같이 메소드를 통해 간접적으로 접근하도록 하는 것

#person 클래스 정의

class Person:
    def __init__(self, name, age):
        self.name = name  #public
        self.__age = age  #private 클래스 내부에서만 접근가능

    def get_age(self):
        return self.__age
    
    def set_age(self):
        self.__age = age







p1 = Person("아이유", 33)
print(p1.name)
#print(p1.__age)
print(p1.get_age())

p1.set_age(20)
print(p1.get_age())

