 #2_class_vs_instance
'''
 클래스 변수 : 모든객체가 공유할 수 있는 변수
 인스텐스 변수 : 객체마다 다른 값을 가지는 변수

'''

# employee 클래스 정의

class Employee:
    #클래스 변수. 모든 Employee 객체가 공유
    company = 'KH Company'

    def __init__(self, name, dept):

        self.name = name
        self.dept = dept

e1 = Employee("송치민","게임개발팀")
e2 = Employee("김성빈","개발1팀")

print(e1.company, e1.name, e1.dept)
print(e2.company, e2.name, e2.dept)

#클래스 변수 변경

Employee.company = 'KH Corp'
print(e1.company, e1.name)
print(e1.company, e1.name)