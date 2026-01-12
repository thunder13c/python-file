import random

def random_level(lev) : #게임 난이도 설정
    if lev == '1': return random.randint(1,50) # 레벨 1 : 1-50 사이 숫자 (랜덤 추출)
    elif lev == '2': return random.randint(1,100) # 레벨 2 : 1-100 사이 숫자 (랜덤 추출)
    elif lev == '3': return random.randint(1,500) # 레벨 3 : 1-500 사이 숫자 (랜덤 추출)
    else : return random.randint(1,100) # 그 외 : 1-100 사이 숫자로 반환 (랜덤 추출)

def keep() : #반복 문구
    print("---------------------------------------")
    input("계속하시려면 아무키나 눌러주세요. ")

def game(x,rank) :#게임 진행 코드 모음

    if x == 1 : #게임 시작을 눌렀을 때
        while 1 :
            print("\n[ 난이도 선택 ] (1) 쉬움 (2) 보통 (3) 어려움") #난이도 선택
            y = input("선택: ") #원하는 난이도 숫자 입력

            ran_ge = random_level(y) #해당 난이도에 맞는 랜덤 숫자 한 개 추출
            count = 0 #정답 맞추는 횟수 카운트(초기화)
            
            while (y=='1' or y=='2' or y=='3') : #난이도 선택 시 게임 시작(맞출 때까지 반복 진행)
                guess = int(input("숫자를 입력해주세요. : ")) #사용자의 예측값 작성
                count += 1 #시도 1번 할 때마다 횟수 카운트 1씩 증가

                #랜덤 추출 값 vs 사용자 예상값
                if (guess > ran_ge) : #정답이 예상값보다 낮을 때
                    print("더 낮게 입력하세요.")
                    
                elif (guess < ran_ge) : #정답이 예상값보다 높을 때
                    print("더 높게 입력하세요.")
                    
                elif (guess == ran_ge): #정답과 예상값이 일치했을 때
                    print(f"정답입니다 ! {count}번째 시도에 정답을 맞추셨습니다 !")
                    name = input("명예의 전당에 등록할 이름을 입력해주세요 : ")
                    rank.append([count, name]) #게임 사용자의 리스트에 이름 및 시도 횟수 정렬

                    aga_in = input("다시 도전하시겠습니까?(Y/N) : ") #재도전 유무 확인

                    if aga_in == 'n' or aga_in == 'N' : #재도전 안 하면 초기 화면으로 돌아감
                        return 
                    else : #재도전 선택하면 난이도 선택으로 돌아감
                        print("난이도 선택 화면으로 돌아갑니다.")
                        #ran_ge = random_level(y)
                        count = 0 #기존에 답 맞추던 횟수는 다시 0으로 초기화
                        break

    elif x == 2 : # 랭킹보기 눌렀을 때
        print("**** 명예의 전당 ****")
        print("---------------------")
        rank.sort() #게임 시도한 사람들 정보를 순서대로 정렬

        for k in range(len(rank)): #1-5위 순위 결정
            if k <= 4: #시도횟수가 적은 순서대로 1-5위 순위 결정
                print(f"{k+1}위 {rank[k][1]} {rank[k][0]}회")

        keep() # 반복 문구 불러오기

    elif x == 3 : #도움말 눌렀을 때
        print("\n [ 게임 실행 시 유의사항 ]")
        print("1. UP/DOWN 게임 메뉴 선택 시 1~5번 사이 숫자를 선택하세요.")
        print("2. 정답을 맞출 때 예측 횟수가 적을 수록 랭킹에 업로드 될 확률이 높습니다.")
        print("================================================================")
        print("행운을 빕니다. GOOD LUCK.\n")
        keep() #반복 문구 불러오기

    elif x == 4 : #관리자모드 눌렀을 때
        print("\n관리자모드")
        keep() #반복 문구 불러오기

    elif x == 5 : #게임 종료 눌렀을 때
        print("\n게임을 종료합니다. 감사합니다.")
        return "exit" #실제로 전체 게임 빠져나와서 프로그램 종료됨.
    
def main() : #메인 코드 (첫 시작)
    rank = []

    while True : #게임 시작 시 제일 초기 화면
        print("   [ UP/DOWN 게임 ]")
        print("========================")
        print("(1) 게임 시작")
        print("(2) 랭킹 보기")
        print("(3) 도움말")
        print("(4) 관리자모드")
        print("(5) 게임 종료")
        print("========================")

        try :
            x = int(input("원하는 메뉴를 선택하세요. : ")) #사용자에게 메뉴 선택 받음 (1-5번 사이)

        except ValueError: #숫자가 아닌, 문자나 특수문자 입력 시
            print("숫자를 입력하세요.") #해당 문구 출력으로 사용자에게 숫자 입력 내용 안내.
            keep() #반복 문구 불러오기

        else :
            result = game(x,rank) #메뉴 선택 시 (숫자 1-5 中 선택) 해당 부분으로 이동

            if result == 'exit' : #종료 선택 시 (메뉴 中 5번 선택) 프로그램 종료
                break

main()