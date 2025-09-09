#

#딕셔너리 맵과 유사
#특징 키 벨류 한 쌍으로 관리 키값은 중복 허용


user = { "name": "홍길동", "age": 20, "phone": "010-2624-6222"}
print(user)


print(user["name"])
print(user["age"])

user["hobby"] = "야구보기"
print(user)

print("키값들만 조회 :" , user.keys())

print("밸류들만 조회 :" , user.values())


#데이터삭제
user.pop("phone")
print(user)