#업앤다운게임_주석
import random
ranks1 = []   #초급랭킹 리스트
ranks2 = []   #중급랭킹 리스트
ranks3 = []   #상급랭킹 리스트


lownumtext = "더 작은 숫자를 입력해 주세요."  #자주쓰이는 게임진행 문장 텍스트화
highnumtext = "더 큰 숫자를 입력해 주세요."   #자주쓰이는 게임진행 문장 텍스트화
correcttext = "올바른 숫자를 입력해 주세요."  #자주쓰이는 게임진행 문장 텍스트화

lownum = repr(lownumtext)   #자주쓰이는 게임진행 문장을 repr처리하여 변수에 저장
highnum = repr(highnumtext) #자주쓰이는 게임진행 문장을 repr처리하여 변수에 저장
correctnum = repr(correcttext) #자주쓰이는 게임진행 문장을 repr처리하여 변수에 저장

def game():   #업앤다운 본게임 함수화
    level = int(input("원하시는 레벨 난이도를 입력해주세요. 1번 low, 2번 middle, 3번 high")) #난도 분기점
    if level == 1: #low레벨 게임 진입
            answer = random.randint(1,50)
            numcount = 1
            while True:
                num = int(input("1부터 50사이 정답이라고 생각되는 숫자를 입력해 주세요."))
                if num == answer:
                    print(f"정답입니다. 정답은{answer}이었고, 시도횟수는 {numcount}였습니다.")
                    username = input("이름을 입력해 주세요 : ")
                    ranks1.append([numcount,username])
                    break          
                elif num > answer:
                    print(lownum)
                    numcount += 1
                elif num < answer:
                    print(highnum)
                    numcount += 1
                else:
                    print(correctnum)
                    numcount += 1
    if level == 2: #middle레벨 게임 진입
            answer = random.randint(1,100)
            numcount = 1
            while True:
                num = int(input("1부터 100사이 정답이라고 생각되는 숫자를 입력해 주세요."))
                if num == answer:
                    print(f"정답입니다. 정답은{answer}이었고, 시도횟수는 {numcount}였습니다.")
                    username = input("이름을 입력해 주세요 : ")
                    ranks2.append([numcount,username])
                    break          
                elif num > answer:
                    print(lownum)
                    numcount += 1
                elif num < answer:
                    print(highnum)
                    numcount += 1
                else:
                    print(correctnum)
                    numcount += 1
    if level == 3: #high레벨 게임 진입
            answer = random.randint(1,500)
            numcount = 1
            while True:
                num = int(input("1부터 500사이 정답이라고 생각되는 숫자를 입력해 주세요."))
                if num == answer:
                    print(f"정답입니다. 정답은{answer}이었고, 시도횟수는 {numcount}였습니다.")
                    username = input("이름을 입력해 주세요 : ")
                    ranks3.append([numcount,username])
                    break          
                elif num > answer:
                    print(lownum)
                    numcount += 1
                elif num < answer:
                    print(highnum)
                    numcount += 1
                else:
                    print(correctnum)
                    numcount += 1


    menunum = int(input("해당하는 번호를 누르세요.\n 1)게임 시작 2)랭킹 보기 3) 도움말 4)관리자 모드 5)게임 종료"))

def rankclear(): #랭크초기화 함수화
    menuclear = int(input("랭크 초기화를 진행합니다. \n 1번은 삭제 2번은 취소입니다. \n 번호를 선택해 주세요."))
    if menuclear == 1:
        ranks1.clear()
        ranks2.clear()
        ranks3.clear()

def rankshow(): #랭크보기 함수화
    ranks1.sort()
    print("초급 난이도 랭킹입니다.")
    if len(ranks1) >=5:
        for i in range(5):
            print(ranks1[i])
    if len(ranks1) < 5:
        for i in range(len(ranks1)): 
            print(ranks1[i])
    ranks2.sort()
    print("중급 난이도 랭킹입니다.")
    if len(ranks2) >=5:
        for i in range(5):
            print(ranks2[i])
    if len(ranks2) < 5:
        for i in range(len(ranks2)): 
            print(ranks2[i])
    ranks3.sort()
    print("상급 난이도 랭킹입니다.")
    if len(ranks3) >=5:
        for i in range(5):
            print(ranks3[i])
    if len(ranks3) < 5:
        for i in range(len(ranks3)):
            print(ranks3[i])            

def main(): #주메인내용 함수화
    
    while True:

        try:
            menunum = int(input("해당하는 번호를 누르세요.\n 1)게임 시작 2)랭킹 보기 3) 도움말 4)관리자 모드 5)게임 종료"))
            

            if menunum == 1:
                game()

            elif menunum == 2:
                rankshow()
                
            elif menunum == 3: #도움말 항목
                print("게임 이용 중 문의사항이 있으신 경우 아래 연락처로 문의 바랍니다.")


            elif menunum == 5:  #종료 항목
                print("게임을 종료합니다.")
                break
            elif menunum == 4:
                rankclear()
            
            elif menunum <= 6:
                print("1~5번까지의 번호를 입력해주세요.")

            else:
                print("1~5번까지의 번호를 입력해주세요.")

        except ValueError:
            print("1~5번까지의 번호를 입력해주세요.")

main() #본코딩 내용