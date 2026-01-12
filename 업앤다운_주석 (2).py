import random #내장 라이브러리
def choice(y,l): #게임 숫자 뽑기 메인함수
    while True:
        q=0 #숫자 뽑는 횟수 - 새로운 게임마다 0으로 초기화
        t=random.randint(1,y) #범위 내에서 랜덤 숫자 뽑기
        while True:
            q +=1 #1회 진행시 1씩 증가
            try: #정수로 입력 시도
                k = int(input(f"숫자를 맞춰보세요!(범위는 {y}까지입니다.) :"))
            except ValueError: #정수가 아닐경우 출력후 재진행
                print("숫자를 입력하세요")
            else: #게임 메인 진행문
                if k==t: #정답
                    print(f"정답입니다! 정답은{t}이고, 시도횟수는 {q}번입니다.")
                    name = input("이름을 입력해주세요 :") #명예의 전당에 등록시킬 이름
                    l.append([q,name]) #명예의 전당 리스트에 등록
                    break
                elif k>t: #숫자가 큰 경우
                    print("DOWN!")
                elif k<t: #숫자가 낮은 경우
                    print("UP!")
                hint(q,t,y) #힌트함수
                    
        retry=int(input("게임을 다시 하시겠습니까? 1. 예  2. 아니오")) #재진행여부
        if retry ==2: #미진행시에만 break
            break
    return l #명예의 전당 반환






def game(x,l): #게임 실행 함수
    print("게임을 시작합니다.")      
    while x==4: #관리자모드에서 최종난이도를 선택하는 특수한 경우
        t=random.randint(1,50000) #관리자모드의 최종난이도 범위 ~5만
        while True:
            k = int(input("숫자를 맞춰보세요. (범위는 알려드리지 않습니다.) :"))
            if k==t: #정답을 맞추면 시스템 종료
                print(f"정답입니다! 정답은{t}입니다.")
                print("모든 것을 완료하셨습니다.")
                print("게임을 종료합니다.")
                exit() #시스템 종료
            elif k>t: #업앤다운 안내
                print("DOWN!")
            elif k<t: #업앤다운 안내
                print("UP!")
    a= int(input("난이도를 선택해주세요 : 1. 쉬움 2. 보통 3. 어려움 : ")) #난이도 설정 입력
    if a ==1: #쉬움 난이도 범위 ~50
            choice(50,l) #메인 게임 진행문
    elif a==2: #보통 난이도 범위 ~100
            choice(100,l) #메인 게임 진행문
    elif a==3: #어려움 난이도 범위 ~500
            choice(500,l) #메인 게임 진행문
    return l #진행 후 명예의전당 반환


def hint(q,t,dif): #힌트 함수
    hint_q = q % 5 #5번 시도마다 제공
    num = dif /2 #절반 범위 제공

    if hint_q ==0: #5로 나누어 떨어질 때 = 5의 배수 = 5번마다 힌트 제공
        hint=input("힌트가 필요하신가요? Y/N :") #힌트제공 여부
        hint=hint.upper() #소문자로 입력시 대문자로 전환
        if hint == "Y": #힌트를 받겠다 선언
            select=int(input("1. 범위 절반으로 줄이기  2. 짝수/홀수  3. 10단위 :")) #힌트의 종류 메뉴 출력
            if select == 1: #범위 절반 줄이기
                if t>= num: #범위의 절반 이상일 경우
                    print(f"{num}이상입니다!")
                else : #범위의 절반 미만일 경우
                    print(f"{num}미만입니다!")
            elif select == 2: #홀짝
                if t%2==0: #2로 나눈 나머지가 0
                    print("짝수입니다!")
                else : #짝수가 아닐 경우
                    print("홀수입니다!")
            elif select == 3 : #10의 단위까지 안내
                ran = int(dif / 10) #난이도별로 10으로 나눈 정수값
                share = t // 10 #위의 계산값의 10으로 나눈 몫
                for j in range(1,ran): #범위별로 반복문 적용
                    if share== j : #10으로 나눈 몫 -> 일의 자리수 탈락
                        print(f"정답은 {j}0대 입니다!")

            else:
                print("잘못 입력하셨습니다. 힌트는 없습니다.")


def num_input(a): #처음에 이해 못하여 입력함수 만들어 보았습니다
    print(a,end="")
    o=int(input(": "))
    return o

def mastermode (x,l): #관리자모드
    print("--- 관리자 모드 ---")
    master=int(input("1. 랭킹 초기화  2. 최고 난이도 실행 : ")) #랭킹 초기화와 5만까지 범위 (힌트x) 만들어보았습니다
    if master == 1: #랭킹초기화
        print("정말 초기화하시겠습니까?")
        really=int(input("초기화시 모든 랭킹이 사라집니다. 1. 예 2. 아니오 : ")) #랭킹초기화를 진짜로 진행할지 한번 더 묻는 질문
        if really ==1: #리스트 비우고 함수밖으로 반환
            l=[] #명예의 전당 리스트 비우기
            return l #명예의 전당 리스트 반환
    elif master == 2: #관리자모드에서 실행할 경우 while문 적용
        print("\n최 고 난 이 도 를 실 행 합 니 다 .")
        print("\n힌트는 존재하지 않습니다.\n")        
        game(x,l) #x=4일 경우의 while문 진행
        return l
    

def legend(l): #명예의 전당
    l.sort() #오름차순 정렬
    print("--- 명예의 전당 ---")
    if len(l)<=5: #데이터 내역이 5개 이하일 경우 오류 뜨는 것 방지를 위하여 5단위로 나눔
        for i in range(len(l)): #데이터가 5개 이하일 경우
            print(f"{i+1}위 - {l[i][1]}  {l[i][0]}회")
    else:
        for i in range(5): #데이터가 5개 이상부터 적용
            print(f"{i+1}위 - {l[i][1]}  {l[i][0]}회")
def help(): #도움말 - 그냥 프린트문 나열 (\n을 어깨너머로 보고 적용해보았습니다)
    print("--- 도움말 ---")
    print("\n이것은 지정된 범위 내에서 자연수인 숫자를 맞추는 게임입니다.")
    print("일정 숫자 입력시 Up or Down을 알려드립니다.")
    print("숫자를 추측해 보세요!!!\n")

def main(): #위의 함수 전체를 합쳐서 만든 main함수
    l=[] #시작시 빈 리스트로 명예의 전당에 사용
    while True:
        x=num_input("1. 게임시작 2. 랭킹보기 3.도움말 4.관리자모드 5.게임종료") #게임 진행 메뉴
        if x==1: #게임 함수 진행
            game(x,l)
        elif x==2: #명예의 전당 함수 진행
            legend(l)
        elif x==3: #도움말 함수 진행
            help()
        elif x==4: #관리자모드 함수 진행
            l = mastermode(x,l)
        elif x==5: #게임 종료
            print("게임을 종료합니다.")
            break
        else: #잘못 입력 안내 후 재진행
            print("잘못 입력하셨습니다.")
    

main() #main함수 진행 코드