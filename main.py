from pip._internal.utils import retry

Quiz_name ='''
=========================================================

                리눅스 명령어 퀴즈

=========================================================
'''

play = "yes"
while play == "yes" :
    score = 0
    print(Quiz_name)
#ㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡ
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
            score += 1  # 맞추면 1개 추가
        else:
            print("오답입니다.")
            print("정답 :", quiz[i][1])
# ㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡ
    print("맞춘 개수 :", score) #
    if score == 3:
        grade= "A"
    elif score == 2:
        grade= "B"
    elif score == 1:
        grade= "C"
    else:
        grade= "F"
    print("점수: ", grade)

    while True:  # yes 또는 no 반복하기위한
        play = input("다시 하겠습니까?(yes or no)").lower()
        if play == "yes":
            print("다시시작합니다")
            break
        elif play == "no":
            break
        else:
            print("yes 또는 no를 입력하세요")




