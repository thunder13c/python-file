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
            answer = random.randint(1,50) #게임정답 설정을 위한 난수설정
            numcount = 1 #시도횟수 변수생성
            while True:
                num = int(input("1부터 50사이 정답이라고 생각되는 숫자를 입력해 주세요.")) #유저가 정답을 입력하는 코드
                if num == answer: #유저가 입력한 값과 설정된 정답이 일치할 경우
                    print(f"정답입니다. 정답은{answer}이었고, 시도횟수는 {numcount}였습니다.") #정답 및 시도횟수 출력
                    username = input("이름을 입력해 주세요 : ") #사용자 이름 입력
                    ranks1.append([numcount,username]) #초급랭킹 리스트에 시도횟수와 이름 전송
                    break          
                elif num > answer: #사용자가 입력한 값이 정답보다 클 경우
                    print(lownum) #안내문
                    numcount += 1 #시도횟수 증가
                elif num < answer: #사용자가 입력한 값이 정답보다 작을 경우
                    print(highnum)#안내문
                    numcount += 1 #시도횟수 증가
                else:
                    print(correctnum) #잘못된 내용을 입력했을 경우 
                    numcount += 1 #시도횟수 증가
    if level == 2: #middle레벨 게임 진입
            answer = random.randint(1,100) #게임정답 설정을 위한 난수설정
            numcount = 1 #시도횟수 변수생성
            while True:
                num = int(input("1부터 100사이 정답이라고 생각되는 숫자를 입력해 주세요.")) #유저가 정답을 입력하는 코드
                if num == answer:#유저가 입력한 값과 설정된 정답이 일치할 경우
                    print(f"정답입니다. 정답은{answer}이었고, 시도횟수는 {numcount}였습니다.") #정답 및 시도횟수 출력
                    username = input("이름을 입력해 주세요 : ") #사용자 이름 입력
                    ranks2.append([numcount,username]) #중급랭킹 리스트에 시도횟수와 이름 전송
                    break          
                elif num > answer: #사용자가 입력한 값이 정답보다 클 경우
                    print(lownum) #안내문
                    numcount += 1 #시도횟수 증가
                elif num < answer: #사용자가 입력한 값이 정답보다 작을 경우
                    print(highnum) #안내문
                    numcount += 1 #시도횟수 증가
                else:
                    print(correctnum) #잘못된 내용을 입력했을 경우
                    numcount += 1 #시도횟수 증가
    if level == 3: #high레벨 게임 진입
            answer = random.randint(1,500) #게임정답 설정을 위한 난수설정
            numcount = 1 #시도횟수 변수생성
            while True:
                num = int(input("1부터 500사이 정답이라고 생각되는 숫자를 입력해 주세요.")) #유저가 정답을 입력하는 코드
                if num == answer: #유저가 입력한 값과 설정된 정답이 일치할 경우
                    print(f"정답입니다. 정답은{answer}이었고, 시도횟수는 {numcount}였습니다.") #정답 및 시도횟수 출력
                    username = input("이름을 입력해 주세요 : ") #사용자 이름 입력
                    ranks3.append([numcount,username]) #상급랭킹 리스트에 시도횟수와 이름 전송
                    break          
                elif num > answer: #사용자가 입력한 값이 정답보다 클 경우
                    print(lownum) #안내문
                    numcount += 1 #시도횟수 증가
                elif num < answer: #사용자가 입력한 값이 정답보다 작을 경우
                    print(highnum) #안내문
                    numcount += 1 #시도횟수 증가
                else:
                    print(correctnum) #안내문
                    numcount += 1 #시도횟수 증가


    menunum = int(input("해당하는 번호를 누르세요.\n 1)게임 시작 2)랭킹 보기 3) 도움말 4)관리자 모드 5)게임 종료"))

def rankclear(): #랭크초기화 함수화
    menuclear = int(input("랭크 초기화를 진행합니다. \n 1번은 삭제 2번은 취소입니다. \n 번호를 선택해 주세요."))
    if menuclear == 1: #1번을 입력하여 랭크초기화 선택
        ranks1.clear() #초급랭킹 리스트 초기화
        ranks2.clear() #중급랭킹 리스트 초기화
        ranks3.clear() #고급랭킹 리스트 초기화

def rankshow(): #랭크보기 함수화
    ranks1.sort() #적은 시도횟수가 상위로 노출되기 위한 정렬 진행
    print("초급 난이도 랭킹입니다.")
    if len(ranks1) >=5: #점수 기록이 5회보다 크거나 같을 때 점수 집계 방식
        for i in range(5):
            print(ranks1[i])
    if len(ranks1) < 5:  #점수 기록이 5회 미만일 때 점수 집계 방식
        for i in range(len(ranks1)): 
            print(ranks1[i])
    ranks2.sort() #적은 시도횟수가 상위로 노출되기 위한 정렬 진행
    print("중급 난이도 랭킹입니다.")
    if len(ranks2) >=5: #점수 기록이 5회보다 크거나 같을 때 점수 집계 방식
        for i in range(5): 
            print(ranks2[i])
    if len(ranks2) < 5: #점수 기록이 5회 미만일 때 점수 집계 방식
        for i in range(len(ranks2)): 
            print(ranks2[i])
    ranks3.sort()
    print("상급 난이도 랭킹입니다.")
    if len(ranks3) >=5:  #점수 기록이 5회보다 크거나 같을 때 점수 집계 방식
        for i in range(5):
            print(ranks3[i])
    if len(ranks3) < 5: #점수 기록이 5회 미만일 때 점수 집계 방식
        for i in range(len(ranks3)):
            print(ranks3[i])            

def main(): #주메인내용 함수화
    
    while True:

        try:
            menunum = int(input("해당하는 번호를 누르세요.\n 1)게임 시작 2)랭킹 보기 3) 도움말 4)관리자 모드 5)게임 종료"))
            

            if menunum == 1:
                game() #게임을 즐기기 위해 생성한 game함수 호출

            elif menunum == 2:
                rankshow() #랭킹을 확인하기 위해 생성한 rankshow함수 호출
                
            elif menunum == 3: #도움말 항목
                print("게임 이용 중 문의사항이 있으신 경우 아래 연락처로 문의 바랍니다.")


            elif menunum == 5:  #종료 항목
                print("게임을 종료합니다.")
                break
            elif menunum == 4:
                rankclear() #랭킹 초기화를 위해 생성한 rankclear함수 호출
            
            elif menunum <= 6: #6이상의 숫자를 입력했을 때를 대응하기 위한 처리
                print("1~5번까지의 번호를 입력해주세요.") 

            else: #그외 내용을 입력했을 대를 대응하기 위한 처리
                print("1~5번까지의 번호를 입력해주세요.")

        except ValueError: #ValueError를 대응하기 위한 예외처리
            print("1~5번까지의 번호를 입력해주세요.")

main() #본코딩 내용