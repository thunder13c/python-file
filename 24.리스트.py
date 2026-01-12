#내장/외장 라이브러리
import random#내장 라이브러리
#업앤다운
ranking = []
while True:
    num = int(input("게임을 시작하시겠습니까? (1/2/3/4/5): "))
    while True:
        if num == 1:
            print("게임 시작")
            y = input("난이도 선택 (a/b/c): ")

            if y == "a":
                z = random.randint(1, 50)
                print("쉬움 난이도")
            elif y == "b":
                z = random.randint(1, 100)
                print("보통 난이도")
            elif y == "c":
                z = random.randint(1, 500)
                print("어려움 난이도")
            else:
                print("난이도 오류")

            print(z)
            count = 0
            while True:
                n = int(input("숫자를 입력하세요: "))
                count += 1

                if n > z:
                    print("더 낮게 설정해주세요")
                elif n < z:
                    print("더 높게 설정해주세요")
                else:
                    name = input("이름을 입력하세요: ")
                    print(f"정답입니다! {z}였고, 시도 횟수는 {count}번입니다.")
                    ranking.append((f"{count}횟수,{y}난이도 ,{name}입니다"))
                    o = input("다시시작 (Y or N): ")
                    break

            if o == "N":
                break
            
        elif num == 2:
            print("랭킹 보기")
            ranking.sort(reverse = False)
            i=0
            if len(ranking) >= 5:
                for i  in range(5):
                    print(ranking[i])
            if len(ranking) < 5:
                for i  in range((len(ranking))):
                    print(ranking[i])

            break
        elif num == 3:
            print("도움말")
        elif num == 4:
            print("관리자모드")
        elif num == 5:
            print("종료하겠습니다.")