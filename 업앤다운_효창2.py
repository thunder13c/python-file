import random

# 1. 랭킹 점수 기록 함수
def update_score(current_data, name, new_score):
    """
    사용자의 점수를 랭킹 리스트에 업데이트하거나 신규 등록하는 함수
    - current_data: 현재 랭킹 리스트 [[이름, 점수], ...]
    - name: 사용자 이름
    - new_score: 이번 게임의 시도 횟수
    """
    is_found = False 
    
    for row in current_data: 
        # 기존에 등록된 이름인지 확인
        if row[0] == name: 
            is_found = True
            
            # 기존 기록보다 더 적은 횟수로 성공했을 경우에만 갱신 (오름차순 랭킹)
            if new_score < row[1]: 
                print(f"[{name}]님의 기록을 갱신하셨습니다. ({row[1]}회 -> {new_score}회)")
                row[1] = new_score
            else:
                print(f"[{name}]님의 최고 기록({row[1]}회)을 넘지 못했습니다.")
            break
            
    # 등록된 이름이 없을 경우 신규 추가
    if not is_found: 
        print(f"[{name}]님 신규 등록 완료!")
        current_data.append([name, new_score])


# 2. 랭킹 출력 함수
def show_ranking(ranking):
    """
    현재 등록된 랭킹 중 상위 5명을 출력하는 함수
    """
    if not ranking:
        print("등록된 랭킹 정보가 없습니다.")
        return

    # 정렬 기준: 1순위 점수(낮을수록 좋음), 2순위 이름(가나다순)
    ranking.sort(key=lambda x: (x[1], x[0]))
    
    # 상위 5명만 슬라이싱
    top_5_data = ranking[:5]

    print("\n=== 명예의 전당 (Top 5) ===")
    for i, (name, score) in enumerate(top_5_data):
        print(f"{i+1}위 {name} : {score}회")
    print("===========================")


# 3. 게임 작동 함수 (핵심 로직)
def play_game(level):
    """
    실제 숫자 맞추기 게임을 진행하는 함수
    - level: 난이도 (1, 2, 3)
    - return: 정답을 맞출 때까지의 시도 횟수
    """
    target_num = 0  # 맞춰야 할 정답 숫자
    count = 0       # 시도 횟수 카운트
    
    # 난이도별 범위 설정
    if level == 1:
        max_range = 50
    elif level == 2:
        max_range = 100
    elif level == 3:
        max_range = 500
    else:
        max_range = 100 # 예외 시 기본값

    # 정답 숫자 생성
    target_num = random.randint(1, max_range)
    print(f"1부터 {max_range}까지 숫자가 뽑혔습니다. 어느 숫자인지 맞춰보세요.")


    # 힌트 시스템 (쉬움, 보통 난이도 전용)
    if level in [1, 2]:
        try:
            hint = int(input("힌트를 선택할 수 있습니다. 1) 범위 절반으로 줄이기 2) 짝수/홀수 3) 10의 자리 4) 힌트 스킵 : "))
        except ValueError:
            print("숫자가 아닌 값이 입력되어 힌트를 스킵합니다.")
            hint = 4 
            
        if hint == 1:
            # 범위를 절반으로 줄이고 숫자를 다시 뽑음
            max_range = max_range // 2
            print(f"범위가 축소되었습니다! 1부터 {max_range}까지 숫자가 다시 뽑혔습니다.")
            target_num = random.randint(1, max_range)
            
        elif hint == 2:
            if target_num % 2 == 0:
                print("힌트: 짝수입니다.")
            else:
                print("힌트: 홀수입니다.")
                
        elif hint == 3:
            tens_digit = target_num // 10
            if tens_digit == 0:
                print("힌트: 한 자리 숫자(0~9)입니다.")
            else:
                print(f"힌트: 10의 자리는 {tens_digit}입니다.")

    # 정답 맞추기 진행
    while True:
        try:
            user_input_str = input(f"정답을 입력해주세요 (1~{max_range}): ")
            user_input = int(user_input_str)
        except ValueError:
            print("[오류] 문자나 공백이 아닌 '숫자'만 입력해주세요.")
            continue

        # 입력 범위 확인
        # 범위 밖의 숫자를 입력하면 카운트하지 않고 경고만 출력
        if user_input < 1 or user_input > max_range:
            print(f"[경고] 범위를 벗어났습니다. 1부터 {max_range} 사이의 숫자를 입력하세요.")
            continue 

        # 유효한 입력일 때만 시도 횟수 증가
        count += 1

        if target_num < user_input:
            print("Down! (정답보다 큰 숫자를 입력했습니다)")
        elif target_num > user_input:
            print("Up! (정답보다 작은 숫자를 입력했습니다)")
        else:
            # 정답을 맞췄을 경우
            print(f"정답입니다! 정답은 {target_num}였고, 시도횟수는 {count}번입니다.")
            break
    
    return count


# 4. 메인 함수 (프로그램 진입점)
def main():
    ranking = [] # 랭킹 데이터를 저장할 리스트
    
    while True:
        print("\n==========================================================================")
        try:
            menu = int(input("1) 게임 시작  2) 랭킹 보기  3) 도움말 4) 관리자 모드 5) 게임 종료: "))
        except ValueError:
            print("[오류] 메뉴 번호(숫자)를 정확히 입력해주세요.")
            continue

        # 1. 게임 시작
        if menu == 1:
            print("랜덤 숫자 맞추기 게임 시작")
            try:
                level_input = input("난이도를 선택하세요. 1. 쉬움(1-50) 2. 보통(1-100) 3. 어려움(1-500): ")
                level = int(level_input)
                if level not in [1, 2, 3]:
                    raise ValueError # 1,2,3이 아니면 강제로 에러 발생시켜 except로 이동
            except ValueError:
                print("잘못된 입력입니다. 기본 설정인 [보통 난이도]로 시작합니다.")
                level = 2
        
            # 게임 실행 후 점수(시도횟수) 반환
            score = play_game(level)

            # 이름 입력 시 공백 방지
            while True:
                name = input("점수 기록을 위해 이름을 입력해주세요: ").strip() # 앞뒤 공백 제거
                if len(name) > 0:
                    break
                print("이름은 한 글자 이상 입력해야 합니다.")
            
            # 랭킹 업데이트
            update_score(ranking, name, score)

            # 재시작 여부 확인
            restart = input("메인 화면으로 돌아가시겠습니까? (Y/N - N 입력시 종료): ").upper()
            if restart == 'N':
                print("게임을 종료합니다.")
                break

        # 2. 랭킹 확인
        elif menu == 2:
            show_ranking(ranking)

        # 3. 도움말
        elif menu == 3:
            print("\n[도움말]")
            print("- 난이도를 선택하면 범위 내의 숫자가 랜덤으로 생성됩니다.")
            print("- Up/Down 힌트를 보고 숫자를 맞추세요.")
            print("- 적은 횟수로 맞출수록 높은 순위에 등록됩니다.")

        # 4. 관리자 모드 (랭킹 초기화)
        elif menu == 4:
            pwd = input("랭킹 초기화를 원하면 '1'번을 누르세요. (취소: 기타 키): ")
            if pwd == '1':
                ranking.clear()
                print("모든 랭킹 데이터가 초기화되었습니다.")
            else:
                print("초기화가 취소되었습니다.")

        # 5. 종료
        elif menu == 5:
            print("게임을 종료합니다. 즐거운 시간 되셨길 바랍니다!")
            break

        # 그 외 메뉴 번호 입력 시
        else:
            print("[경고] 존재하지 않는 메뉴 번호입니다. 다시 입력하세요.")

if __name__ == "__main__":
    main()