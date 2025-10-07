import random
def load_questions(filename):
    questions = []
    with open(filename, "r") as f:
        for line in f:
            parts = line.strip().split("|")
            if len(parts) == 5:
                question = {
                    "question": parts[0],
                    "options": parts[1:4],
                    "answer": parts[4].strip()
                }
                questions.append(question)
    return questions
def conduct_quiz(player_name, questions):
    print(f"\n--- {player_name}, it's your turn! ---")
    score = 0
    selected = random.sample(questions, 10)
    for i, q in enumerate(selected, 1):
        print(f"\nQ{i}. {q['question']}")
        for opt in q['options']:
            print(opt)
        ans = input("Your answer (A/B/C): ").strip().upper()
        if ans == q['answer']:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! Correct answer: {q['answer']}")
    print(f"\n{player_name}'s Score: {score}/10\n")
    return score

def winning_note(name_list):
    notes = [
        "Outstanding performance! You’ve conquered the quiz!",
        "Brilliant minds at work — what a match!",
        "Incredible teamwork of intellect!",
        "Knowledge shines brightest today!",
        "Superb effort and flawless answers!"
    ]
    return random.choice(notes) + f" Congratulations {', '.join(name_list)}!"

def main():
    filename = "Question.txt"
    questions = load_questions(filename)
    
    if len(questions) < 10:
        print("Not enough questions in file (need at least 10).")
        return

    players = ["Player 1", "Player 2", "Player 3"]
    scores = {}

    for player in players:
        scores[player] = conduct_quiz(player, questions)

    print("=== Final Scores ===")
    for p, s in scores.items():
        print(f"{p}: {s}/10")


    highest_score = max(scores.values())

   
    winners = [p for p, s in scores.items() if s == highest_score]

    print("\n Winner(s):", ", ".join(winners))
    print(winning_note(winners))

if __name__ == "__main__":
    main()
