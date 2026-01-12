#내장/외장 라이브러리 
import random #내장 라이브러리 
a = random.randint(1,100) #1부터 100까지 정수값 반환
#업앤다운
56       input= 40    56>40 "더 높게 입력해주세요!"
1. 값을 맞추면 "정답입니다! {}이였고, 시도횟수는 {}번이였습니다."
2. 게임이 끝나면 > 메뉴 import random # 내장 라이브러리

random.seed(1)
a = random.randint(1, 100) # a = 18

while True:
    game = int(input("게임을 시작하시겠습니까? 시작하시려면 1번을, 종료하시려면 2번을 입력해주세요: "))
    if (game == 1):
        print('"게임 시작"')
        n = 0
        while True:
            num = int(input("1부터 100사이의 정수를 입력해주세요: "))
            n += 1
            if(num == a):
                print(f"정답입니다! 정답은 {a}였고, 시도 횟수는 {n}번이었습니다.")
                break
            elif(1 <= num < a):
                print("오답입니다. 입력하신 숫자가 정답보다 작습니다. 참고해서 다시 시도해보세요.")
            elif(a < num <= 100):
                print("오답입니다. 입력하신 숫자가 정답보다 큽니다. 참고해서 다시 시도해보세요.")
            else:
                print("잘못된 값을 입력하셨습니다. 다시 시도해보세요.")
    elif (game == 2):
        print('"게임 종료"')
        break
    else:
        print("잘못된 값을 입력하셨습니다. 다시 입력해주세요.")
3. 2번을 누르면 종료되는 게임.

print(a)
while True:
    if x == 1:
        print("게임 시작합니다.")