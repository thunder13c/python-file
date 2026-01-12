#def main(), def game() 써서 업앤다운 만들기
import random
def main():
    a = input("1번 게임시작 / 2번 게임종료: ")
    if a == "1":
        print("게임 시작")
        game()
    elif a == "2":
        print("게임 종료")



def game():
    count = 0
    level = input("난이도를 선택하세요 쉬움:e / 보통:n / 어려움h: ")
    if level == "e":
        answer = int(input("값을 입력하세요: "))
        count += 1
        a = random.randint(1,50)
        if answer > a:
            print("down")
        elif answer < a:
            print("up")
        elif answer == a:
            print("정답은 {a}였고 {count}번 시도하셨습니다")

    elif level == "n":
        answer = int(input("값을 입력하세요: "))
        count += 1
        b = random.randint(1,100)
        if answer > b:
            print("down")
        elif answer < b:
            print("up")
        elif answer == b:
            print("정답은 {b}였고 {count}번 시도하셨습니다")

    elif level == "h":
        answer = int(input("값을 입력하세요: "))
        count += 1
        c = random.randint(1,500)
        if answer > c:
            print("down")
        elif answer < c:
            print("up")
        elif answer == c:
            print("정답은 {c}였고 {count}번 시도하셨습니다")