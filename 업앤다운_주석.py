def game(x,y,rank): # 업앤다운 게임

    import random
    
    while True:
        count = 0 # count = 시도횟수
        num = random.randint(x,y) # x부터 y까지 숫자 중에 고르기

        while True:

            count += 1 # 게임 할 때마다 시도횟수 1회씩 추가

            ans = int(input(f"{x}부터 {y} 중에서 번호를 뽑아주세요. : "))
            print(f"뽑으신 번호는 {ans}입니다.")

            if num == ans:
                print(f"정답입니다! 시도횟수는 {count}입니다.")
                name_input = input("이름을 입력하세요. : ")
                rank.append([count, name_input.strip()]) # 이름을 입력하면 공백 제거
                break

            elif num > ans: # 사용자가 고른 숫자가 정답보다 작을 때
                print("UP!")

            elif num < ans: # 사용자가 고른 숫자가 정답보다 클 때
                print("DOWN!")

            h = count % 5 # 시도횟수 5번마다 힌트 제공

            if h == 0:
                hint = input("힌트를 보시겠습니까? Y / N : ")

                if hint.upper() == "Y" : # 대소문자 무관
                    print("a. 범위 절반으로 줄이기 b. 짝수 / 홀수 힌트 c. 가장 큰 자릿수 힌트")
                    hint_select = input("a / b / c : ")

                    if hint_select.lower() == "a": # 범위 절반으로 줄이기
                        if num >= (y/2):
                            print(f"{y/2}부터 {y}의 값입니다.")
                        else:
                            print(f"{x}부터 {(x/2)-1}의 값입니다.")
                    
                    elif hint_select.lower() == "b": # 홀짝 힌트
                        if num % 2 == 0:
                            print("짝수입니다.")
                        else :
                            print("홀수입니다.")

                    elif hint_select.lower() == "c": # 가장 큰 자릿수 힌트

                        if num // 1000 != 0 : # 천의 자리가 가장 클 때 천의 자리만 출력
                            thou = num // 1000 % 10
                            print(f"천의 자리는 {thou}입니다.")

                        elif num // 100 != 0 : # 백의 자리가 가장 클 때 백의 자리만 출력
                            hun = num // 100 % 10
                            print(f"백의 자리는 {hun}입니다.")

                        elif num // 10 != 0 : # 십의 자리가 가장 클 때 십의 자리만 출력
                            ten = num // 10 % 10
                            print(f"십의 자리는 {ten}입니다.")

        retry = input("다시 도전? Y / N : ")
        if retry.upper() == "N": # 대소문자 무관
            break

def mode1(rank): # 1. 게임 시작 탭

    import random
    
    print("게임을 시작합니다.")
    print("난이도를 선택하세요." \
    " a. 쉬움 1-50" \
    " b. 보통 1-100" \
    " c. 어려움 1-500")
    dif = input("난이도 : ")

    if dif.lower() == "a": # 쉬움 선택 (대소문자 무관)
        
        game(1,50,rank) # 1부터 50까지 번호 뽑기

    elif dif.lower() == "b": # 보통 선택 (대소문자 무관)

        game(1,100,rank) # 1부터 100까지 번호 뽑기

    elif dif.lower() == "c": # 어려움 선택 (대소문자 무관)
        
        game(1,500,rank) # 1부터 500까지 번호 뽑기
        
    else :
        print("잘못 고르셨습니다. 난이도 a, b, c 중에서 골라주세요.")

def mode2(rank): # 2. 명예의 전당 탭
    
    print("명예의 전당")
    rank.sort()

    if len(rank) <= 5 : # 전체 기록에서 5위까지만 출력
        for i in range(len(rank)):
            print(f"{i+1}위 {rank[i][1]} {rank[i][0]}회")

    else :
        for i in range(4): # 참가 인원이 5명 이내여도 출력
            print(f"{i+1}위 {rank[i][1]} {rank[i][0]}회")

def mode3(): # 3. 도움말 탭
    print("도움말 - 준비중입니다.")

def mode4(rank): # 4. 관리자 모드 탭

    print("관리자 모드")
    pw_count = 0 # 비밀번호 오류 횟수 계산

    while True:
        
        try :
            pw = int(input("관리자 모드를 실행하려면 비밀번호를 입력하세요. (PW = 1234) : "))
            pw_count += 1 # 비밀번호 입력할 때 마다 로그인 시도 횟수 1회씩 추가

        except ValueError: # 관리자 비밀번호가 숫자가 아닐 경우
            print("숫자를 입력하세요.")

        else: # 관리자 비밀번호가 숫자일 경우
            if pw == 1234: # 관리자 비밀번호를 제대로 입력한 경우
                
                print("1. 기록 초기화 2. 준비 중입니다.")
                ad_select = int(input("선택하세요. : "))
                
                if ad_select == 1:
                    
                    print("현재까지의 기록입니다.")
                
                    rank.sort() # 기록 순위별 정리

                    for i in range(len(rank)): # 기록 전체 출력
                        print(f"{i+1}위 {rank[i][1]} {rank[i][0]}회")

                    ad1 = input("기록을 초기화하시겠습니까? Y / N : ")
                    
                    if ad1.upper() == "Y": # 대소문자 무관
                        
                        rank.clear() # 기록 초기화

                        if len(rank) == 0: # 기록 초기화 후 확인 문구
                            print("기록이 초기화되었습니다.")
                            print("초기화면으로 돌아갑니다.")
                            break
                        break
                        
        
                    elif ad1.upper() == "N": # 대소문자 무관
                        break

            else: # 관리자 비밀번호가 숫자지만 틀린 경우
                print(f"비밀번호가 틀렸습니다. ({pw_count}회 오류)")
                
                if pw_count == 5: # 관리자 비밀번호 5회 오류 시 게임 종료
                    print("5회 오류로 게임을 종료합니다.")
                    quit()

def main(): # 업앤다운 게임 프로그램

    rank = [] # 전역변수

    while True:

        print("1) 게임 시작 2) 랭킹 보기 3) 도움말 4) 관리자 모드 5) 게임 종료")
        
        mode = int(input("번호를 선택하세요. : "))

        if mode == 1: # 1. 게임 시작

            mode1(rank) # mode1(rank) = 1. 게임 시작 탭 / 매개변수 : 게임 결과 반영해서 rank 꺼내기

        elif mode == 2: # 2. 랭킹 보기
            
            mode2(rank) # mode2(rank) = 2. 명예의 전당 탭 / 매개변수 : mode1에서 반영된 rank 보여주기
            
        elif mode == 3: # 3. 도움말

            mode3() # mode3() = 3. 도움말 탭

        elif mode == 4: # 4. 관리자 모드

            mode4(rank) # mode4(rank) = 4. 관리자 모드 탭 / 매개변수 : 게임 결과 반영한 rank 초기화할 때 사용

        elif mode == 5: # 5. 게임 종료
            print("게임을 종료합니다.")
            break # while문 종료

main() # 업앤다운 게임 프로그램 실행