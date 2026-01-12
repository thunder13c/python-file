        if s2 == 1:
            while True:
                c = ['가위', '바위', '보']
                a = random.choice(c)
                user = input('가위 바위 보!: ')
                if user == a:
                    print('무승부')
                elif (user == '가위' and a == "보") or (user == '바위' and a == "가위") or (user == '보' and a == "바위"):
                    u += 1
                    print('이겼다')
                elif (user == '가위' and a == "바위") or (user == '바위' and a == "보") or (user == '보' and a == "가위"):
                    ai += 1
                    print('졌다')
                if u == 2 and ai < 2:
                    print('승리했습니다.')
                    break
                elif ai == 2 and u < 2:
                    print('패배했습니다.')
                    break