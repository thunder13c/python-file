import random

#랭킹 점수 기록 함수 
def update_score(current_data, name, new_score):
    is_found = False 
    
    for row in current_data: 
        if row[0] == name: #점수가 기록되어 있는 지 체크
            is_found = True
            
            if new_score < row[1]: #더 높은 점수일 때, 갱신 
                print(f"[{name}]님의 기록을 갱신하셨습니다. ({row[1]}회 -> {new_score}회)")
                row[1] = new_score
            else:
                print(f"[{name}]님의 최고 기록({row[1]}회)을 넘지 못했습니다.")
            break
            
    if not is_found: #신규 추가
        print(f"[{name}]님 신규 등록 완료!")
        current_data.append([name, new_score])

#랭킹 출력 함수 
def show_ranking(ranking):
    if not ranking:
        print("등록된 랭킹 정보가 없습니다.")
        return

    #점수 -> 이름 순으로 정렬
    ranking.sort(key=lambda x: (x[1], x[0]))
    top_5_data = ranking[:5]

    print("\n=== 명예의 전당 (Top 5) ===")
    for i, (name, score) in enumerate(top_5_data):
        print(f"{i+1}위 {name} : {score}회")
    print("===========================")

#게임 작동 함수 
def play_game(level):
    target_num = 0  #문제
    count = 0       #점수
    
    #난이도 설정
    if level == 1:
        max_range = 50
    elif level == 2:
        max_range = 100
    elif level == 3:
        max_range = 500
    else:
        max_range = 100

    target_num = random.randint(1, max_range)
    print(f"1부터 {max_range}까지 숫자가 뽑혔습니다. 어느 숫자인지 맞춰보세요.")

    #난이도 쉬움과 보통만 힌트 제공 
    if level in [1, 2]:
        try:
            hint = int(input("힌트를 선택할 수 있습니다. 1) 범위 절반으로 줄이기 2) 짝수/홀수 3) 10의 자리 4) 힌트 스킵 : "))
        except ValueError:
            hint = 4 
            
        if hint == 1:
            max_range = max_range // 2
            print(f"1부터 {max_range}까지 숫자가 다시 뽑혔습니다.")
            target_num = random.randint(1, max_range)
            
        elif hint == 2:
            if target_num % 2 == 0:
                print("힌트: 짝수입니다.")
            else:
                print("힌트: 홀수입니다.")
                
        elif hint == 3:
            tens_digit = target_num // 10
            if tens_digit == 0:
                print("힌트: 한 자리 숫자입니다.")
            else:
                print(f"힌트: 앞의 자리는 {tens_digit}입니다.")

    #게임 진행
    while True:
        try:
            user_input = int(input("정답을 입력해주세요: "))
        except ValueError:
            print("숫자만 입력해주세요.")
            continue

        count += 1

        if target_num < user_input:
            print("Down! (정답보다 큰 숫자를 입력했습니다)")
        elif target_num > user_input:
            print("Up! (정답보다 작은 숫자를 입력했습니다)")
        else:
            print(f"정답입니다! 정답은 {target_num}였고, 시도횟수는 {count}번입니다.")
            break
    
    return count

#메인 함수
def main():
    ranking = [] 
    
    while True:
        print("\n==========================================================================")
        try:
            menu = int(input("1) 게임 시작  2) 랭킹 보기  3) 도움말 4) 관리자 모드 5) 게임 종료: "))
        except ValueError:
            print("숫자를 입력해주세요.")
            continue

        if menu == 1:
            print("랜덤 숫자 맞추기 게임 시작")
            try:
                level = int(input("난이도를 선택하세요. 1. 쉬움(1-50) 2. 보통(1-100) 3. 어려움(1-500): "))
                if level not in [1, 2, 3]:
                    print("잘못된 난이도입니다. 보통 난이도로 시작합니다.")
                    level = 2
            except ValueError:
                print("숫자를 입력하지 않아 보통 난이도로 시작합니다.")
                level = 2
        
            score = play_game(level)

            name = input("점수 기록을 위해 이름을 입력해주세요: ")
            update_score(ranking, name, score)

            restart = input("메인 화면으로 돌아가시겠습니까? (Y/N - N 입력시 종료): ").upper()
            if restart == 'N':
                print("게임을 종료합니다.")
                break

        elif menu == 2:
            show_ranking(ranking)

        elif menu == 3:
            print("\n[도움말]")
            print("- 숫자를 입력하여 랜덤으로 생성된 숫자를 맞추는 게임입니다.")
            print("- 시도 횟수가 적을수록 랭킹이 높아집니다.")

        elif menu == 4:
            pwd = input("랭킹 초기화를 원하면 1번을 누르세요. 취소하려면 아무 키나 누르세요: ")
            if pwd == '1':
                ranking.clear()
                print("랭킹이 초기화되었습니다.")
            else:
                print("초기화 취소")

        elif menu == 5:
            print("게임을 종료합니다.")
            break

        else:
            print("잘못된 번호를 누르셨습니다. 다시 입력하세요.")

if __name__ == "__main__":
    main()