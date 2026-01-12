#반복문
""" for 변수 in 반복횟수/범위:
    print(변수) """
#숫자를 반환 받는 for문
for i in range(5): #0 1 2 3 4
    print(i)
#문자 자체를 반복하는 for문
for i in range(5): #0 1 2 3 4
    print("안녕하세요")

for i in range(5):  #0 1 2 3 4
    print(f"{i+1}위 입니다.")

for i in range(1,6): #1 2 3 4 5 (start, end)
    print(f"{i}위 입니다.")
#300400500
""" for i in range(3,6):
    print(i*100,end = "") """

for i in range(1,6,2): #(start, end, step)
    print(i) # 1+step
#3의 배수를 100까지만 출력하는 코드를 작성해보기
# 1. step 3의 배수
for i in range(3,100,3):
    print(i)
# 2. step 사용하지 않고, if를 사용한 3의 배수
for i in range(1,100):
    if i % 3 == 0:
        print(i)
for i in range(5,0,-1):
    print(i)
*
**
***
****
#for문은 무조건 1개만 / input("몇 층 찍으실껀가요?")
 ****
  ***
   **
    *

    *
   ***
  *****
 *******
