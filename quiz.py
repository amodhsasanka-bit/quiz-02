quiz = [
    ("What is 2 + 2? ", "4"),
    ("What color do you get by mixing blue and yellow? ", "green"),
    ("Which planet is called the Red Planet? ", "mars"),
]

score = 0

print("Welcome to the quiz!\n")

for question, answer in quiz:
    guess = input(question).strip().lower()

    if guess == answer:
        print("Correct!\n")
        score = score + 1
    else:
        print("Not quite. The answer is", answer.title(), "\n")

print("You got", score, "out of", len(quiz), "correct!")
