
import random


def hint(cnt, num, n):
    if num >= 100:
        if cnt == 5:
            print(f'힌트: 100의 자리 수는 {num//100}입니다.')
        elif cnt == 8:
            print(f'힌트: 10의 자리 수는 {((num - num//100 * 100) // 10)}입니다.')
    elif num < 100:
        if cnt == 5:
            print(f'힌트: 10의 자리 수는 {num//10}입니다.')
                        


def admin(rank, 초고난도):
    reset = input('랭킹을 초기화하시겠습니까? (Y/N): ')
    if reset == 'Y':
        rank = []
    elif reset == "N":
        hidden = input('히든 메뉴를 확인하시겠습니까? (Y/N): ')
        if hidden == "Y":
            add_level = input('히든: 초고난도를 추가할까요? (Y/N): ')
            if add_level == "Y":
                초고난도 = 1
        elif hidden == "N":
            True
    return rank, 초고난도



def help():

    while True:
        try:
            des = int(input('1) 사용 방법 2) 문의하기'))

        except ValueError:
            print('숫자를 입력해주세요.')
            continue

        if des < 1 or des > 2:
            print('!ERROR!')
            continue

        if des == 1:
            print('[메뉴 설명]')
            print('1. 업앤다운 게임을 시작합니다.')
            print('2. TOP5 랭킹이 나타납니다.')
            print('3. 메뉴 설명이 나타나요. 지금 이거! 전화문의도 가능합니다:)')
            print('4. 랭킹을 초기화할 수 있어요. (히든 메뉴도 있어요!)')
            print('5. 게임을 종료합니다.')
        elif des == 2:
            print('고객 센터 전화번호: 02)12345678')


def restart():
    re = input('다시 도전하시겠습니까?(Y/N) :')
    if re == 'Y':
        return True
    elif re == 'N':
        return False



def show_rank(rank):
    rank.sort()
    for r in range(len(rank)):
        if r < 5:
            if rank[r][2] == 1:
                print(f'{r+1}위 {rank[r][1]} {rank[r][0]}회 난이도:[쉬움]')
            elif rank[r][2] == 2:
                print(f'{r+1}위 {rank[r][1]} {rank[r][0]}회 난이도:[보통]')
            elif rank[r][2] == 3:
                print(f'{r+1}위 {rank[r][1]} {rank[r][0]}회 난이도:[어려움]')
            elif rank[r][2] == 4:
                print(f'{r+1}위 {rank[r][1]} {rank[r][0]}회 난이도:[초고난도]')


def game(max_n, level, rank):
    cnt = 0
    num = random.randint(1, max_n)
    while True:
        try:
            n = int(input('숫자를 입력하세요: '))
        except ValueError:
            print('숫자를 입력해주세요.')
            continue
        
        cnt += 1
        if num < n:
            print('DOWN')
            hint(cnt, num, n)
        elif num > n:
            print('UP')
            hint(cnt, num, n)
        else:
            print(f'정답입니다! 숫자는 {num}이었고, 시도횟수는 {cnt}번이었습니다.')
            
            while True:
                name = input('이름을 입력해주세요: ').strip()
                if name.isdigit():
                    print('숫자로만 입력할 수 없습니다.')
                    continue
                
                dup = False
                for r in rank:
                    if r[1] == name:
                        dup = True
                        break

                if dup == True:
                    print('이미 등록된 이름입니다. 다른 이름을 입력해주세요.')
                    continue            
                
                break

            rank.append([cnt, name, level])
            break
    



def main():
    rank = []
    초고난도 = 0

    while True:
        
        try:
            menu = int(input('1) 게임 시작 2) 랭킹 보기 3) 도움말 4) 관리자 모드 5) 게임 종료 :'))

            if menu < 1 or menu > 5:
                print('!ERROR!')
                continue

        except ValueError:
            print('숫자를 입력해주세요.')
            continue
            
        
        if menu == 1:
            
            while True:

                if 초고난도 == 0:
                    try:
                        level = int(input('난이도를 선택하세요 1)[쉬움] 2)[보통] 3)[어려움] :'))

                        if menu < 1 or menu > 3:
                            print('!ERROR!')
                            continue

                    except ValueError:
                        print('숫자를 입력해주세요.')
                        continue

                elif 초고난도 == 1:
                    try:
                        level = int(input('난이도를 선택하세요 1)[쉬움] 2)[보통] 3)[어려움] 4)[초고난도] :'))

                        if menu < 1 or menu > 4:
                            print('!ERROR!')
                            continue

                    except ValueError:
                        print('숫자를 입력해주세요.')
                        continue
                    
                
                if level == 1:
                    game(50, 1, rank)

                elif level == 2:
                    game(100, 2, rank)

                elif level == 3:
                    game(500, 3, rank)

                elif level == 4:
                    game(1000, 4, rank)
                    초고난도 = 0

                if not restart():
                    break
                
        elif menu == 2:
            show_rank(rank)

        elif menu == 3:
            help()

        elif menu == 4:
            rank, 초고난도 = admin(rank, 초고난도)

        elif menu == 5:
            print('게임을 종료합니다.')
            break


main()
