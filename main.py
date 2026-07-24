import random

Q1 = ["상위 폴더로 이동하는 명령어는?", "cd .."]
Q2 = ["파일의 내용을 화면에 출력하는 명령어는?", "cat"]
Q3 = ["지금까지 입력했던 명령어 목록을 확인하는 명령어는?", "history"]
Q4 = ["현재 작업 중인 디렉터리의 경로를 출력하는 명령어는?", "pwd"]
Q5 = ["터미널 화면을 깨끗하게 지우는 명령어는?", "clear"]

questions = [Q1, Q2, Q3, Q4, Q5]

# 랜덤으로 3문제 선택
quiz = random.sample(questions, 3)

# 3문제 출제
for i in range(3):
    print(i + 1, "번 문제")
    print(quiz[i][0])
# 사용자 정답 입력
    answer = input("정답 : ")
# 조건문(대소문자 구별없이 정답 , 틀릴시 바로바로 정답 공개)
    if answer.lower() == quiz[i][1].lower():
        print("정답입니다!")
    else:
        print("오답입니다.")
        print("정답 :", quiz[i][1])

    print()