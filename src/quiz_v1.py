game = "да"
name = input("Введите свое имя : ")

while game.strip().lower() == "да":
    score = 0

    print(f"Привет {name}, это мой тест по математике.")

    first_question = int(input("Сколько будет 3 * 10 ? "))

    if first_question == 30:
        print("Верно!")
        score += 1
    else:
        print("Неверно, правильный ответ : 30")

    second_question = int(input("Сколько будет корень девяти ? "))

    if second_question == 3:
        print("Верно!")
        score += 1
    else:
        print("Неверно, правильный ответ : 3")

    third_question = int(input("Сколько будет 2 * 22 ? "))

    if third_question == 44:
        print("Верно!")
        score += 1
    else:
        print("Неверно, правильный ответ : 44")

    fourth_question = input("Самая высокая гора на планете Земля : ")

    if fourth_question.strip().lower() == "эверест":
        print("Верно!")
        score += 1
    else:
        print("Неверно, правильный ответ : Эверест")

    print(f"{name}, твой результат : {score} из 4.")

    if score == 4:
        print("Отлично! Ты молодец!")
    elif score == 3:
        print("Хорошо! Ты молодец!")
    elif score == 2:
        print("Неплохо! Ты молодец!")
    else:
        print("Ты можешь лучше! Попробуй еще раз!")

    game = input("Сыграть еще? (да/нет) : ")
print("Спасибо за игру!")