import json

def load_questions(filename):
    with open(filename, "r", encoding="utf-8") as f:
        questions = json.load(f)
        return questions

def load_records(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            records = json.load(f)
    except FileNotFoundError:
        records = []
    return records

def save_records(records_file, new_record):
    records = load_records(records_file)
    records.append(new_record)

    with open(records_file, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=4)

def load_best_score(records_file):
    records = load_records(records_file)
    best_score = records[0]["score"]
    best_name = records[0]["name"]

    for record in records:
        if best_score < record["score"]:
            best_score = record["score"]
            best_name = record["name"]
    
    return best_name, best_score

def ask(q):
    user_answer = input(q["question"] + "  ")
    if user_answer.lower().strip() == q["answer"].lower():
        print("Верно!")
        return True
    else:
        print(f"Неверно, правильный ответ : {q['answer']}")
        return False

def result(score, total):
    if score == total:
        return f"{name}, все верно."
    elif score > total/2:
        return f"{name}, больше половины."
    return f"{name}, попробуй еще."

def game(question_list):
    incorrect_list = []
    score = 0
    
    for q in question_list:
        if ask(q):
            score += 1
        else:
            incorrect_list.append(q["question"])

    return score, incorrect_list

questions_list = load_questions("questions.json")

game_status = "Да"
name = input("Как тебя зовут? ")

print(f"Привет {name}!!!")

while game_status.lower().strip() == "да":
    final_score, incorrect_answers = game(questions_list)

    print(f"Очки : {final_score} из {len(questions_list)}.")
    print(result(final_score, len(questions_list)))

    if incorrect_answers != []:
        print("Ошибки :")
        for error in incorrect_answers:
            print("-", error)
    else:
        print("Ошибок нету.")

    new_record = {"name": name, "score": final_score, "total": len(questions_list)}

    save_records("records.json", new_record)

    best_name, best_score = load_best_score("records.json")

    print(f"Лучший результат: {best_name} - {best_score}")
    print("Ты молодец!!!")

    game_status = input("Сыграть еще? (Да/Нет) ")
