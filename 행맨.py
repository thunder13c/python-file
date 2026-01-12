import random
import os
import time

filename = "ranking_note"

filename = "ranking_note" #파일생성
if not os.path.exists(filename):
    f = open(filename, "w", encoding="utf-8")
    f.close()
#파일에서 랭킹 불러오기
ranking = [] #랭킹 기억
f = open(filename, "r", encoding="utf-8")
lines = f.readlines()
f.close()
for line in lines:
    line = line.strip()
    if line == "":
        continue
WORDS = {
    "과일": ["apple", "pear", "banana", "orange", "grape", "strawberry", "pineapple"],
    "동물": ["cat", "dog", "tiger", "lion", "elephant", "hippopotamus", "crocodile"],
    "IT용어": ["pip", "python", "java", "linux", "database", "programming", "interface"]}
def game():
    while True:
        print("게임 시작")
        time.sleep(1)
        print(3)
        time.sleep(1)
        print(2)
        time.sleep(1)
        print(1)
        while True:
            try:
                heart = int(input("하트 개수: "))
                if heart > 0: break
                else: print("하트는 1개 이상이어야 합니다.")
            except:
                print("숫자를 입력하세요")
        while True:
            try:
                카테고리_선택 = int(input("카테고리 선택 (1.과일/2.동물/3.IT용어): "))
                y = 카테고리_설정(카테고리_선택)
                if y: break
                else: print("1, 2, 3 중에서 선택하세요")
            except:
                print("숫자를 입력하세요")
        word_list = WORDS[y]
        while True:
            try:    
                난이도_선택 = int(input("난이도 선택 (1/2/3): "))
                z = 난이도_설정(난이도_선택, word_list)
                if z: break
                else: print("1, 2, 3 중에서 선택하거나 해당 난이도에 단어가 있는지 확인하세요")
            except:
                print("숫자를 입력하세요")
                
        word = random.choice(z)
        guessed = []
        display = ["_"] * len(word)
        count = 0
        while heart > 0:
            print("단어: ", end="")
            for x in display: 
                print(x, end=" ")
            print(f"(남은 목숨: {heart})")
            n = input("알파벳 입력: ").lower()
            if not ('a' <= n <= 'z') or len(n) != 1:
                print("알파벳 한 글자만 입력해 주세요.")
                continue
            if n in guessed:
                print(f"이미 '{n}'을(를) 입력했습니다! 목숨은 깎이지 않습니다.")
                continue
            guessed.append(n)
            count += 1
            if n in word:
                print("맞았습니다")
                for i in range(len(word)):
                    if word[i] == n:
                        display[i] = n
            else:
                print("틀렸습니다")
                heart -= 1
            if "_" not in display:
                print(f"정답은 [ {word} ]였으며, 총 {count}번 시도했습니다.")
                name = input("이름을 입력하세요: ") #이름 입력
                ranking.append((f"{name},{count}횟수,{난이도_선택}난이도,{heart}시작하트 입니다"))
                ranking_save()
                break
        if heart<=0:
                print(f"실패... 정답은 {word}였습니다.")
        o = input("\n다시 시작하시겠습니까? (y / n): ").lower()
        if o == 'y':
            continue
        else:
            print("메뉴로 돌아갑니다.")
            break
def 카테고리_설정(카테고리_선택):
    if 카테고리_선택 == 1:
        return "과일"
    elif 카테고리_선택 == 2:
        return "동물"
    elif 카테고리_선택 == 3:
        return "IT용어"
    else:
        return
def 난이도_설정(난이도_선택, word_list):
    if 난이도_선택 == 1:
        return [w for w in word_list if 3 <= len(w) <= 4]
    elif 난이도_선택 == 2:
        return [w for w in word_list if 3 <= len(w) <= 6]
    elif 난이도_선택 == 3:
        return [w for w in word_list if len(w) >= 7]
    else:
        return
def ranking_list():
    print("랭킹 보기")
    ranking.sort(reverse = False)
    if len(ranking) >= 5:
        for i in range(5):
            print(f"{i+1}위 {ranking[i]}")
    else:
        for i in range((len(ranking))):
            print(f"{i+1}위 {ranking[i]}")
def help():
    print("도움말")
    try:
        도움말_모드_num = int(input("도움말 모드? (1.게임설명/2.카테고리/3.난이도설명): "))
        if 도움말_모드_num == 1:
            print("게임 설명\n행맨다운 게임 설명")
        elif 도움말_모드_num == 2:
            print("카데고리 설명\n카테고리 게임 설명")
        elif 도움말_모드_num == 3:
            난이도_num = int(input("난이도 모드? (1/2/3): "))
            난이도(난이도_num)
    except ValueError:
        print("숫자를 입력해야 합니다.")
def 난이도(난이도_num):
    print("난이도")
    if 난이도_num == 1:
        print("쉬운 난이도")
    elif 난이도_num == 2:
        print("중간 난이도")
    elif 난이도_num == 3:
        print("어려운 난이도")
def 관리자():
    print("관리자모드")
    pw = input("비밀번호를 입력하세요: ")
    if pw == "1234":
        try:
            관리자_모드_num = int(input("관리자 모드? (1.랭킹초기화 or 2.임의 기능): "))
            if 관리자_모드_num == 1:
                ranking.clear()
                if os.path.exists(filename):
                    os.remove(filename)
                    print("파일 삭제 완료:", filename)
                else:
                    print("삭제할 파일이 없음:", filename)
                print("랭킹초기화")
            elif 관리자_모드_num == 2:
                print("임의 기능")
        except ValueError:
            print("숫자를 입력해야 합니다.")
    else:
        print("비밀번호가 틀렸습니다.")
def end():
    print("종료하겠습니다.")
def ranking_save():
    f = open(filename, "w", encoding="utf-8")
    for r in ranking:
        f.write(str(r) + "\n")
    f.close()
def main():
    while True:
        try:
            num = int(input("게임을 시작하시겠습니까? (1.게임시작/2.랭킹보기/3.도움말/4.관리자모드/5.게임종료): "))
            if num == 1:
                game()
                ranking_save()
            elif num == 2:
                ranking_list()
            elif num == 3:
                help()
            elif num == 4:
                관리자()
            elif num == 5:
                end()
                break
        except ValueError:
            print("숫자를 입력해야 합니다.")
main()