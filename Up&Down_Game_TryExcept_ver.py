# 업앤다운 게임 def main(). ask() : 재시도, input() 입력 /츨력/게임/메뉴 
# 업앤다운 메뉴, 게임, 출력, 입력 
#def 이용해서 game()함수 호출로 게임 만들기 

import random 

# ------------- 사용자 정의 함수 -------------


# 메뉴얼/도움말 함수 
def manual() :
    print("도움말")
    print("# 게임을 시작하면 난이도를 설정할 수 있습니다. ")
    print("# 힌트 기능을 키면, 시도 횟수 5회 이상 시 '십의자리' 힌트를 알려줍니다.")
    print("# 정답을 맞추면 랭킹에 등록됩니다. 랭킹은 Top5까지 보여줍니다. ")
    print() 

# 게임 바로 도전 할 것인지 질문 함수 
def ask(Rank,on) : # 업앤다운 질문 
    # 예외 처리 
    try :
        replay = input("바로 게임 다시 도전? (Y/N) :")
        if(replay == "Y") :
            game(Rank,on) #게임 시작 
        elif (replay == "N") :
            print("메뉴화면으로 돌아갑니다.")
        
    except ValueError :
        print("옳바른 선택지를 입력해주세요.")

    finally :
        print("프로그램 종료")



# 관리자모드 함수 
def admin(Rank,on) :
    # 예외처리 
    while True :
        try:
            print("관리자 모드") 
            fun = int(input("1)랭킹 초기화 2)힌트기능 켜기 3) 힌트기능 끄기 : "))
            if fun == 1:
                print("랭킹을 초기화합니다.")
                Rank.clear()  

            elif fun == 2:
                print("힌트기능을 켰습니다.")
                on = True
        
            elif fun == 3:
                print("힌트기능을 껐습니다.")
                on = False

            return on
        
        except ValueError :
            print("숫자를 입력하세요")
            continue


        

def show_rank(Rank) : 
    print()
    length = len(Rank)
    Rank.sort(key=lambda x: x[1]) # reverse=False)
    #print(Rank)
    if length >= 5 : # 여기로 가지 않음 
        length = 5
    print("명예의 전당 (5위까지 출력)")
    for i in range(0,length) :
        print(f"{i+1}위 {Rank[i][0]} {Rank[i][1]}회")

# 업앤다운 게임 함수 
def game(Rank,on) : # 게임 
    
    # 힌트 on/off 상태 알려줌  
    if on == True : 
        print("힌트가 켜져있습니다.")
    else : 
        print("힌트가 꺼져있습니다.")

    # 게임 시작  
    print("게임을 시작합니다.\n")
    print("난이도를 선택해주세요.")
    level = (input("a. 쉬움 1-50 b. 보통 1-100 c.어려움 1-500 : "))
    cnt = 0
   
    if level == "a" :
        num = random.randint(1,50) # 1- 50 까지 정수값 반환 
        print(f"실제 정답 미리보기 : {num}")

        while True:
            if (on == True and cnt >= 5)  :
                print(f"십의 자리는 {hint(num)}")
                on  = False
            
            # 입력 값 예외처리  
            try :
                N = int(input("1~50까지 정수 중 예상 숫자 입력해주세요. :"))
            except :
                print("숫자를 입력해주세요.")
                continue

            
            if(N>50 or N<1) :
                print("범위를 벗어난 수 입니다. 시도 횟수에 count 되지 않습니다.")
                continue
            cnt += 1

            if(N == num) :
                print(f"정답입니다! {num}이었고, 시도횟수는 {cnt}번 이었습니다.")
                print("이름을 입력해주세요.")
                name = input() 
                Rank.append([name,cnt])
                # 점수 기록만 넣기 
                break
            elif(N>num) :
                print(f"현재 시도 횟수 : {cnt}")
                print("더 낮게 입력해주세요!")
            elif(N<num) :
                print(f"현재 시도 횟수 : {cnt}")
                print("더 높게 입력해주세요!")

    elif level == "b" :
        num = random.randint(1,100) # 1- 100 까지 정수값 반환 
        print(f"실제 정답 미리보기 : {num}")
        while True:
                
            if (on == True and cnt >= 5)  :
                print(f"십의 자리는 {hint(num)}")
                on  = False
            
            # 입력 값 예외처리 
            try :
                N = int(input("1~100까지 정수 중 예상 숫자 입력해주세요. :"))
            except :
                print("숫자를 입력해주세요.")
                continue
                
            if(N>100 or N<1) :
                print("범위를 벗어난 수 입니다. 시도 횟수에 count 되지 않습니다.")
                continue
            cnt += 1
            if(N == num) :
                print(f"정답입니다! {num}이었고, 시도횟수는 {cnt}번 이었습니다.")
                print("이름을 입력해주세요.")
                name = input()
                Rank.append([name,cnt])
                break
            elif(N>num) :
                print("더 낮게 입력해주세요!")
            elif(N<num) :
                print("더 높게 입력해주세요!")

    elif level == "c" :
        num = random.randint(1,500) # 1- 500 까지 정수값 반환 
        print(f"실제 정답 미리보기 : {num}")
        while True:
            if (on == True and cnt >= 5)  :
                print(f"십의 자리는 {hint(num)}")
                on  = False

            # 입력 값 예외처리 
            try : 
                N = int(input("1~500까지 정수 중 예상 숫자 입력해주세요. :"))
            except :
                print("숫자를 입력해주세요.")
                continue

            if(N>500 or N<1) :
                print("범위를 벗어난 수 입니다. 시도 횟수에 count 되지 않습니다.")
                continue
            cnt += 1
            if(N == num) :
                print(f"정답입니다! {num}이었고, 시도횟수는 {cnt}번 이었습니다.")
                print("이름을 입력해주세요.")
                name = input()
                Rank.append([name,cnt])
                break
            elif(N>num) :
                print("더 낮게 입력해주세요!")
            elif(N<num) :
                print("더 높게 입력해주세요!")
            else :
                print("숫자만 입력해주세요.")
    else :
        print("난이도를 다시 선택해주세요.")
   


# 힌트 함수 
def hint(num) : # 5번이상 시도 시, 십의 자리 힌트 제공  

    print("5번 이상 시도되어 십의자리 힌트를 제공합니다. ")
    if num >= 100 :
        result = (num // 10) % 10
    else :
        result = (num // 10)
    return result


# 메인함수  
def main() : # 업앤다운 main 
    Rank = [] 
    running =True
    on= False
    
    while running :

        print("원하시는 번호를 입력해주세요.")
        try :
            menu = int(input("1)게임시작 2)랭킹보기 3)도움말 4)관리자 모드 5)게임종료 :"))
        except ValueError :
            print("숫자를 입력해주세요.")
            continue

        if menu == 1 : # 게임시작 
            game(Rank,on)
            ask(Rank,on)

        elif menu == 2 : # 랭킹보기 
            show_rank(Rank)
        elif menu == 3 : # 도움말 
            manual()
        elif menu == 4 : # 관리자 모드 
            on = admin(Rank,on)
        elif menu == 5 : # 게임 종료 
            print("게임을 종료합니다.")
            running = False
        else : 
            print("선택 가능한 번호로 다시 입력해주세요.")



# ------------- 메인함수 실행 -------------   
        
# 메인 함수 실행 
main()