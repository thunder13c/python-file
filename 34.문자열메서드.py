import random
n = 0       #회차

def random_lotto() :            #로또 추첨 함수
    while len(lotto) < 6:
        x = random.randint(1,45)
        if x not in lotto:
            lotto.append(x)

def print_number() :            #로또 추첨 번호 출력 함수
    lotto.sort()                    #추첨 완료 후 정렬

    for i in lotto:                 #로또 [] 없애기 작업
        print(i, end = " ")
    print()

def lotto_game(n) :      #로또 자동 게임 함수
    print(f"{n+1}회차 추첨 결과(자동)")
    random_lotto()
    print_number()   

    return n + 1

def lotto_game_2(n, lotto) :    #로또 반자동 게임 함수
    stop = False                # 100 입력 여부 확인

    while len(lotto) < 6 and stop == False :
        while True :
            y = int(input("1~45 사이의 숫자를 입력하시오. 수동을 종료하시려면 100을 입력해주세요 :"))

            if 1 <= y <= 45 and y not in lotto:     # 정상 입력
                lotto.append(y)
                break               

            elif y == 100:                          # 수동 종료
                stop = True
                break               

            else:
                print("잘못된 입력입니다. 다시 입력하세요.")
    
    if stop == True :               # 자동 추첨
        random_lotto()          

    print(f"{n+1}회차 추첨 결과(반자동)")
    print_number()

    return n + 1

def history_m(history) :
    print("로또 추첨 이력")
    for i in range(len(history)):
        print(f"{history[i][0]}회차", end = " ")
        for a in history[i][1]: 
            print(a, end = " ")
        print()

def lotto_result() :
    lotto_R = []
    print("로또 결과 확인")
    while len(lotto_R) < 6 :
        r = random.randint(1,45)
        if r not in lotto_R :
            lotto_R.append(r)
    lotto_R.sort()
    print("로또 당첨 번호 발표 : ", end = " ")

    for i in lotto_R :
        print(i, end = " ")
    print()

history = []

while True :
    try:
        menu = int(input("1. 추첨(자동) 2. 추첨(수동) 3. 이력 보기 4. 결과 확인 5. 종료"))
    except:
        
    lotto = []

    if menu == 1:
        n = lotto_game(n)
        history.append([n,lotto])   #이력
    
    elif menu == 2:
        n = lotto_game_2(n, lotto)
        history.append([n,lotto])
        

    elif menu == 3:
        history_m(history)

    elif menu == 4:
        lotto_result()
            
    elif menu == 5:
        print("로또번호 추출기를 종료합니다.")
        break

    else :
        print("1~5 사이 메뉴의 숫자를 눌러주세요.")