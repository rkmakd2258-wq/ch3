# 논리 연산자로 조건식 만들기

# and : 두 항이 모두 참이면 결과가 참
# 두 항은 bool 결과도 bool (숫자, 문자 X)
print(True and True)
print(True and False)

# or(논리합) : 하나라도 참이면 결과가 참
print(True or False)
print(False or False)

# 변수를 사용해서 조건식 만들기
age = 20
money = 10000
# 나이가 20살 이상이고, 소지금이 20000원 이상이면 참
# 두 조건을 모두 만족하면 true(참)
print(age>=20 and money>=20000)

# not : 부정 연산자
# bool값을 반대로 바꿈 
print(not True)
