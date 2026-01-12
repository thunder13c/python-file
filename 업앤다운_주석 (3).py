import random

#업앤다운 메뉴
def main():
    #리스트 선언하기
    score_list = []
    rank_list = []
    recent_list = []
    idea_list = []
    #메뉴선택
    select_num(score_list, rank_list, recent_list, idea_list)
#시작 - 메뉴선택
def select_num(score_list, rank_list, recent_list, idea_list):
    while True:
        try:
            #게임메뉴 입력문구
            start = int(input("1) 게임 시작 2) 랭킹 보기 3) 도움말 4) 관리자 모드 5) 게임 종료 >> ").strip())
            #1번 게임시작
            if start == 1:
                select_mode(score_list,rank_list, recent_list)
            #2번 랭킹보기
            elif start == 2:
                ranking(rank_list)
            #3번 도움말
            elif start == 3:
                help(idea_list)
            #4번 관리자모드    
            elif start == 4:
                admin(score_list, rank_list, recent_list, idea_list)
            #5번 게임종료
            elif start == 5:
                while True:
                    #게임종료 확인문구
                    ask_end = input("게임이 종료됩니다. 정말 종료할까요? y/n >> ").strip().lower()
                    #게임종료 확인
                    if ask_end == "y":
                        return False
                    #게임종료 취소
                    elif ask_end == "n":
                        break
        #숫자 아닌 문자를 입력했을 때
        except ValueError:
            print("숫자를 입력해주세요.")

#1-1 게임 시작(난이도 선택)
def select_mode(score_list, rank_list, recent_list):
    while True:
        #난이도 딕셔너리
        m = {"a":50, "b":100, "c":500}
        mode = input("난이도 선택 a. 쉬움 1- 50 b. 보통 1 - 100 c. 어려움 1- 500 >> ").strip().lower()
        #난이도 선택시
        try:
            limit = m[mode]
            #정답 생성
            answer = random.randint(1, limit)
            print(answer)
            #게임 진행
            t = play(answer)
            #점수 저장
            save_score(t, score_list, rank_list, recent_list)
            #재시도
            if ask_retry() == True:
                continue
            else:
                return
        #딕셔너리에 없는 값 입력했을 때
        except KeyError:
            print("a, b, c 중에 입력해주세요.")
#1-1-1 게임 진행
def play(answer):
    #시도횟수 t
    t = 0
    while True:
        try:
            #숫자입력 입력문구
            num = int(input("숫자 입력 >> ").strip())
            t += 1
            #정답보다 높은 값을 입력했을 때
            if num > answer:
                print("DOWN! 더 낮은 숫자를 입력하세요.")
            #정답보다 낮은 값을 입력했을 때            
            elif num < answer:
                print("UP! 더 높은 숫자를 입력하세요.")
            #정답을 입력했을 때
            elif num == answer:
                print(f"축하드립니다! {t}번만에 성공하셨습니다! 정답은 {answer}입니다.")
                print()
                return t
        #숫자 아닌 문자를 입력했을 때
        except ValueError:
            print("숫자를 입력해주세요.")

#1-1-2 점수저장
def save_score(t,score_list, rank_list, recent_list):
    score = t
    #오름차순 정렬을 위해 공간배치 +10000
    new_score = 10000 + score
    user_name = input("플레이어 이름을 입력해주세요: ").strip()

    #score_list에 score값 저장
    score_list.append(score)
    print("등록되었습니다", user_name, score, "회")
    print()

    #rank_list에 오름차순 정렬된 rank값 저장 - 10001홍길동 형태
    rank = str(new_score) + user_name #rank 리스트 만들기(점수+이름)
    recent_list.append(rank) #그대로의 값
    rank_list.append(rank) #rank_list에 값 넣기
    rank_list.sort(reverse = False) #rank_list 오름차순정렬 

#1-1-3 재시도
def ask_retry():
    while True:
        #재시도 입력문구
        retry1 = input("다시 도전하시겠습니까? y/n >> ").strip().lower()
        #재시도 확인
        if retry1 == "y":
            return True
        #재시도 취소
        elif retry1 == "n":
            print("메뉴로 돌아갑니다.")
            print()
            return False
        #다른 값 입력시 다시 while
        else:
            print("y 또는 n을 입력해주세요.")

#2번 랭킹보기
def ranking(rank_list):
    #명예의 전당 제목
    print("== 명예의 전당 ==")
    #랭크 인원 count로 확인
    count = len(rank_list)
    #5개 초과의 랭크가 있을 때 5등까지만 나오게 함
    if count > 5:
        count = 5
    #10001홍길동 형태의 값에서 인덱스를 이용해 r_score r_name 생성
    for j in range(count):
        data = rank_list[j]
        r_score = int(data[:5]) - 10000
        r_name = data[5:]
        print(f"{j+1}위 {r_name}님 {r_score}회")
    print()

#3번 도움말
def help(idea_list):
    while True:
        #도움말 입력문구
        h = input("무엇을 도와드릴까요? 1) 게임설명 2) 의견남기기 3) 뒤로가기 >> ").strip()
        #게임설명
        if h == "1":
            print("Up Down을 통해 랜덤한 숫자를 맞추는 게임입니다.")
            print()
        #의견 남기기
        elif h == "2":
            idea = input("의견을 자유롭게 남겨주세요. >> ").strip()
            idea_list.append(idea)
            print("소중한 의견 감사합니다.")
            print()
        #뒤로가기
        elif h == "3":
            break
        else:
            print()
#4번 관리자모드
def admin(score_list, rank_list, recent_list, idea_list):
    print("관리자 모드에 접속하셨습니다.")
    while True:
        #관리자모드 입력문구
        setting = int(input("1) 랭킹 초기화하기 2) 최근 기록 확인하기 3) 의견 확인하기 4) 뒤로가기 >> ").strip())
        #랭킹 초기화
        if setting ==  1:
            reset()
        #최근기록 확인
        elif setting == 2:
            recent()
        #의견 확인
        elif setting == 3:
            x = len(idea_list)
            #의견이 없을 경우
            if x == 0:
                print("아직 의견이 없습니다.")
            #의견 표시하기
            for i in range(x):
                print(f"{i+1}번째 의견: {idea_list[i]}")
            print()
        #뒤로가기
        elif setting == 4:
            print("관리자모드를 종료합니다.")
            print()
            break
        else:
            print()
#4-1 랭킹 초기화
def reset(score_list, rank_list):    
    #초기화 확인문구
    check = input("정말 초기화 하시겠습니까? ㅜ.ㅜ y/n >> ").strip().lower()
    if check == "y":
        #초기화 확인
        rank_list.clear()
        score_list.clear()
        print("초기화 완료!")
        print()
        #초기화 취소
    elif check == "n":
        print("실행 취소!")
        print()
    else:
        print()
#4-2 최근 기록 확인
def recent(recent_list):
    print("== 최근 플레이 기록 (최신순) ==")
    #최근 기록 10개 표시하기
    count = len(recent_list)
    count1 = count
    #0회 플레이 했을 경우
    if count == 0:
        print("플레이 기록이 없습니다.")
    #최대 10개까지 표시하기
    if count >= 10:
        count1 = 10
    #최근 기록 표시하기
    for j in range(count1):
        data = recent_list[-j-1]
        r_score = int(data[:5]) - 10000
        r_name = data[5:]
        print(f"{r_name}님 {r_score}회")
#실행
main()