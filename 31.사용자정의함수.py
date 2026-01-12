#전역/지역

x = 10 #전역
def func():
    y = 5 #지역
    print(x)
    print(y)
    return y

#Error
""" x = 10
def func1():
    x = x + 1 
    return x
func1() """
#실행 가능
x = 10
def func1():  #연산만 할 수 있도록
    return x + 1 
func1()
#immutable(변경 할 수 없는) vs mutable(변경 할 수 있는)
#immutable
#숫자, 문자, 튜플
#mutable
#리스트, 딕셔너리, 셋
#원본 유지 x
data1 = {"x":10}
def func3(s):
    s["x"] += 1

func3(data1)
print(data1) #원본 수정 출력

#원본 유지 o
data2 = {"x":10}
def func4(s):
    data3 = s.copy() #얕은 복사
    data3["x"] += 1
    return data3
new_data = func4(data2)
print(data2)    #원본
print(new_data) #수정본
def 
    print("출력 중입니다..")
    return 1 True
def g()
    1
    h()
    2

def h()
    1
    2
main() #업앤다운 
# 1. 업앤다운 게임 def 묶어서 전체 코드 업로드 (선행)
# 2. 업앤다운 게임 def main(), ask(), input() 입력/출력/게임/메뉴

# 업앤다운 메뉴/ 업앤다운 게임 / 업앤다운 출력, 입력
# 로또번호 메뉴/ 로또번호 실행 / 로또번호 출력, 입력

def admin(num):
    print("관리자 모드\n")
    g = input_int("랭킹을 초기화하려면 1번, 힌트 개수를 변경하려면 2번을 선택하세요 : ")
    if g == 1:
        rank = [] 
    elif g == 2:
        num = input_int("힌트는 최대 3개 제공됩니다. 힌트 개수를 입력하세요 : ")
    return num