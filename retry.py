while play="yes" :
    retry = input("다시 하겠습니까?(yes or no)")
    if retry == "yes":
        print("다시시작합니다")
        break
    elif retry == "no":
        break()
    else:
        print("yes 또는 no를 입력하세요")
