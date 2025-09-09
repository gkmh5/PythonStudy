#
# 튜플
 # 특징 불변 순서유지 중복허용

t = (1,2,3,2,2)
print(t)

#인덱싱. 슬라이싱 가능함
print(t[0])
print(t[-1])
print(t[1:3])

print("튜플에저장된 2의 갯수:",t.count(2))
print(t.index(3))

#튜플은 값을 변경할 수 없다

# t[1] = 20
