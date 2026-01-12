
import random


def hint(cnt, num, n):                              # 힌트 함수: cnt - 시도횟수, num - 정답 숫자, n - 입력 숫자   
    if num >= 100:                                  # 정답 숫자가 세 자리일 경우            
        if cnt == 5:                                # 힌트: 5번 시도 후 백의 자리 수 제공
            print(f'힌트: 100의 자리 수는 {num//100}입니다.')
        elif cnt == 8:                              # 힌트: 8번 시도 후 십의 자리 수 제공
            print(f'힌트: 10의 자리 수는 {((num - num//100 * 100) // 10)}입니다.')
    elif num < 100:                                 # 정답 숫자가 두 자리일 경우   
        if cnt == 5:                                # 힌트: 8번 시도 후 십의 자리 수 제공
            print(f'힌트: 10의 자리 수는 {num//10}입니다.')
                        


def admin(rank, 초고난도):                          # 관리자 모드 함수: rank - 랭킹, 초고난도 - (스위치)
    reset = input('랭킹을 초기화하시겠습니까? (Y/N): ')
    if reset == 'Y':
        rank = []                                  # 랭킹 초기화
    elif reset == "N":
        hidden = input('히든 메뉴를 확인하시겠습니까? (Y/N): ')
        if hidden == "Y":
            add_level = input('히든: 초고난도를 추가할까요? (Y/N): ')
            if add_level == "Y":
                초고난도 = 1                        # 초고난도 스위치 ON
        elif hidden == "N":
            True
    return rank, 초고난도



def help():                                              # 도움말 모드 함수

    while True:
        try:
            des = int(input('1) 사용 방법 2) 문의하기'))    # 사용자 입력 받기

        except ValueError:                               # 문자 입력했을 경우 Error
            print('숫자를 입력해주세요.')
            continue

        if des < 1 or des > 2:                           # 1번이나 2번 외의 숫자를 입력했을 경우 Error
            print('!ERROR!')
            continue

        if des == 1:                                    # 1번을 입력하면 메뉴 설명
            print('[메뉴 설명]')
            print('1. 업앤다운 게임을 시작합니다.')
            print('2. TOP5 랭킹이 나타납니다.')
            print('3. 메뉴 설명이 나타나요. 지금 이거! 전화문의도 가능합니다:)')
            print('4. 랭킹을 초기화할 수 있어요. (히든 메뉴도 있어요!)')
            print('5. 게임을 종료합니다.')
            break
        elif des == 2:                                  # 2번을 입력하면 전화번호 제공
            print('고객 센터 전화번호: 02)12345678')
            break


def restart():                                          # 재도전 함수
    re = input('다시 도전하시겠습니까?(Y/N) :')
    if re == 'Y':                                       # 'Y' 입력 시 난이도 선택으로
        return True
    elif re == 'N':                                     # 'N' 입력 시 메뉴로
        return False



def show_rank(rank):                                                          # 랭킹보기 모드 함수
    rank.sort()                                                               # 랭킹 시도횟수 기준 오름차순 정렬
    for r in range(len(rank)):
        if r < 5:   # TOP5만 보여줌
            if rank[r][2] == 1:     # 난이도가 1일 경우
                print(f'{r+1}위 {rank[r][1]} {rank[r][0]}회 난이도:[쉬움]')     # 난이도 쉬움 표시
            elif rank[r][2] == 2:   # 난이도가 2일 경우
                print(f'{r+1}위 {rank[r][1]} {rank[r][0]}회 난이도:[보통]')     # 난이도 보통 표시
            elif rank[r][2] == 3:   # 난이도가 3일 경우
                print(f'{r+1}위 {rank[r][1]} {rank[r][0]}회 난이도:[어려움]')   # 난이도 어려움 표시
            elif rank[r][2] == 4:   # 난이도가 4일 경우
                print(f'{r+1}위 {rank[r][1]} {rank[r][0]}회 난이도:[초고난도]')  # 난이도 초고난도 표시


def game(max_n, level, rank):                                   # 게임 시작 모드: max_n - 최대숫자, level - 난이도, rank - 랭킹
    cnt = 0     # 시도횟수 초기화
    num = random.randint(1, max_n)                              # 1부터 최대숫자까지 중에 랜덤으로 하나 뽑기
    while True:
        try:
            n = int(input('숫자를 입력하세요: '))     
        except ValueError:                                      # 문자 입력 시 Error
            print('숫자를 입력해주세요.')
            continue
        
        cnt += 1                                                # 숫자 한번 입력할 때마다 시도 횟수 1씩 증가
        if num < n:                                             # 입력 숫자가 정답 숫자보다 크면 'DOWN' 표시
            print('DOWN')
            hint(cnt, num, n)
        elif num > n:                                           # 입력 숫자가 정답 숫자보다 작으면 'UP' 표시
            print('UP')
            hint(cnt, num, n)
        else:                                                   # 입력 숫자가 정답 숫자랑 같으면 정답!
            print(f'정답입니다! 숫자는 {num}이었고, 시도횟수는 {cnt}번이었습니다.')
            
            while True:                                         
                name = input('이름을 입력해주세요: ').strip()      # 이름 공백 제거해서 입력 받기
                if name.isdigit():                              # 숫자로만 되어 있는 경우 다시 받기
                    print('숫자로만 입력할 수 없습니다.')
                    continue
                
                dup = False                                     # 중복 스위치 OFF
                for r in rank:                                  # 입력 받은 이름이 랭킹에 있는지 확인
                    if r[1] == name:
                        dup = True                              # 중복된 이름이면 중복 스위치 ON
                        break

                if dup == True:                                 # 중복 스위치가 ON일 경우
                    print('이미 등록된 이름입니다. 다른 이름을 입력해주세요.')
                    continue                                    # 다시 입력 받기
                
                break

            rank.append([cnt, name, level])
            break
    

def select_level(level, rank, 초고난도):                # 난이도 함수
    if level == 1:                                     # 난이도 1일 때, 범위 (1~50)
        game(50, 1, rank)

    elif level == 2:                                   # 난이도 2일 때, 범위 (1~100)
        game(100, 2, rank)

    elif level == 3:                                   # 난이도 3일 때, 범위 (1~500)
        game(500, 3, rank)

    elif level == 4:                                   # 난이도 4일 때, 범위 (1~1000)
        game(1000, 4, rank)
        초고난도 = 0                                    # 초고난도 스위치 OFF

    return 초고난도


def main():                                             # 메인 함수
    rank = []                                           # 비어 있는 랭킹 만들기
    초고난도 = 0                                         # 초고난도 스위치 OFF

    while True:
        
        try:
            menu = int(input('1) 게임 시작 2) 랭킹 보기 3) 도움말 4) 관리자 모드 5) 게임 종료 :'))

            if menu < 1 or menu > 5:                    # 1~5 외의 숫자를 입력했을 경우 Error
                print('!ERROR!')
                continue

        except ValueError:                              # 문자 입력했을 경우 Error
            print('숫자를 입력해주세요.')   
            continue
            
        
        if menu == 1:                                   # 1. 게임 시작
            
            while True:

                if 초고난도 == 0:                         # 초고난도 스위치 OFF일 경우
                    try:
                        level = int(input('난이도를 선택하세요 1)[쉬움] 2)[보통] 3)[어려움] :'))

                        if menu < 1 or menu > 3:        # 1~3 이외의 숫자 입력 시 Error
                            print('!ERROR!')
                            continue

                    except ValueError:                  # 문자 입력 시 Error
                        print('숫자를 입력해주세요.')
                        continue

                elif 초고난도 == 1:                      # 초고난도 스위치 ON일 경우
                    try:
                        level = int(input('난이도를 선택하세요 1)[쉬움] 2)[보통] 3)[어려움] 4)[초고난도] :'))

                        if menu < 1 or menu > 4:        # 1~3 이외의 숫자 입력 시 Error
                            print('!ERROR!')
                            continue

                    except ValueError:                  # 문자 입력 시 Error
                        print('숫자를 입력해주세요.')
                        continue
                    
                
                초고난도 = select_level(level, rank, 초고난도)

                if not restart():                       # 재시도에서 'N'입력 시 메뉴로
                    break
                
        elif menu == 2:                                 # 2. 랭킹 보기
            show_rank(rank)

        elif menu == 3:                                 # 3. 도움말
            help()

        elif menu == 4:                                 # 4. 관리자 모드
            rank, 초고난도 = admin(rank, 초고난도)        # rank, 초고난도 값 업데이트

        elif menu == 5:                                 # 5. 게임 종료
            print('게임을 종료합니다.')
            break


main()

