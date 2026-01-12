import random                # 랜덤 숫자 생성을 위한 import
ranks = []                   # 랭킹 생성을 위한 리스트 생성
a = random.randint(1,50)     # 난이도 하 범위 설정               
b = random.randint(1,100)    # 난이도 중 범위 설정
c = random.randint(1,500)    # 난이도 상 범위 설정
d = random.randint(1,10)     # 난이도 최하 범위 설정
i = 0

def game(count):
    def main(menu):
        count = 0
        level = input("게임을 시작합니다. 상/중/하 중 난이도를 선택해주세요: ")     # 난이도 선택을 위한 입력
        if level == "하":
            count += 1 
            while True:
                answer = int(input("정답을 맞혀주세요: "))                   # 사용자 답 입력
                if answer > a :                                          # 사용자의 답이 정답보다 클 때
                    count += 1
                    print("DOWN")
                
                elif answer < a :                                        # 사용자의 답이 정답보다 작을 때
                    count += 1 
                    print("UP")
                
                else :                                                   # 사용자의 답과 정답이 같을 때
                    print("정답")
                    name = input("이름을 입력해주세요: ")
                    ranks.append([count,name])
                    print(ranks)
                    break

        elif level == "중":
            count += 1 
            while True:
                answer = int(input("정답을 맞혀주세요: "))                   # 사용자 답 입력
                if answer > b :                                           # 사용자의 답이 정답보다 클 때
                    count += 1 
                    print("DOWN")
                
                elif answer < b :                                         # 사용자의 답이 정답보다 작을 때
                    count += 1 
                    print("UP")
                
                else :
                    print("정답")                                         # 사용자의 답과 정답이 같을 때
                    name = input("이름을 입력해주세요: ")
                    ranks.append([count,name])
                    print(ranks)
                    break
        else:
            count += 1 
            while True:
                if count > 5:                              # 사용자가 5번 이상 시도하며 정답을 못 맞추고 있을 때
                    ten = (c % 10)
                    print(f"힌트: {ten}입니다.")             # 일의 자리 힌트
                    if (c % 2) == 1 :                      # 홀수
                        print("힌트: 홀수입니다.")
                    elif (c % 2) == 0 :                    # 짝수
                        print("힌트: 짝수입니다.")

                answer = int(input("정답을 맞혀주세요: "))      # 사용자 답 입력
                if answer > c :                              # 사용자의 답이 정답보다 클 때
                    count += 1
                    print("DOWN")
                
                elif answer < c :                           # 사용자의 답이 정답보다 작을 때
                    count += 1 
                    print("UP")
                
                elif answer == c:                           # 사용자의 답과 정답이 같을 때 
                    print("정답")
                    name = input("이름을 입력해주세요: ")
                    ranks.append([count,name])
                    print(ranks)
                    break
    main = main(menu)                                    # 메인 메뉴로 돌아오기

while True: 
    text = "hello up and down"
    print(text.title())
    menu = input("1) 게임 시작 2) 랭킹 보기 3) 도움말 4) 관리자 모드 5) 게임 종료 ")    # 메뉴
    count = 0

    if menu == "1":                                 # 1) 게임 시작 선택 
        count = game(count)
    
    if menu == "2":                                 # 2) 랭킹 보기 선택
        ranks.sort()
        if len(ranks) < 1:                    # 기록이 존재하지 않을 때
            print("랭킹 기록이 존재하지 않습니다.")
        
        else:
            print("명예의 전당")
            for k in range(i+1):
                if k < 6:
                    print(f"{k+1}위 {ranks[k][1]} {ranks[k][0]}회")
    
    elif menu == "3":                               # 3) 도움말 선택
        print("도움말 모드입니다.")
        help = input("게임에 대한 설명이 필요하십니까? (Y/N) :")
        if help == "Y":
            print("게임 시작을 누르고, 상/중/하 중 난이도를 선택한 후 정답을 맞혀주세요. 반복횟수가 적을수록 랭킹에서 상위권을 차지하실 수 있습니다.")
            print("도움말 모드를 종료합니다.")
            break
        
    elif menu == "4":                              # 4) 관리자 모드 선택
        re = input("관리자 모드입니다. 랭킹을 초기화하시겠습니까? (Y/N): ")     # 랭킹 초기화 여부 
        if re == "Y":
            ranks.clear()
            print(ranks)

        else:
            easy = input("관리자를 위한 최하 난이도로 게임을 진행하시겠습니까? (Y/N): ")    # 관리자 최하 난이도 모드 진행 여부
            if easy == "Y":
                count += 1 
                while True:
                    answer = int(input("정답을 맞혀주세요: "))  # 사용자 답 입력
                    if answer > d :                          # 사용자의 답이 정답보다 클 때
                        count += 1
                        print("DOWN")
                
                    elif answer < d :                       # 사용자의 답이 정답보다 작을 때
                        count += 1 
                        print("UP")
                
                    else :                                  # 사용자의 답과 정답이 같을 때
                        print("정답")
                        print("게임이 끝났으므로 관리자 모드를 종료합니다.")
                        break

    elif menu == "5":                                       # 5) 게임 종료 선택
        print("게임을 종료합니다.")
        break