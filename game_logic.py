from data import colors
from random import randint

def generate_secret_code():
    rand_nams = set()
    while True:
        num = randint(1, 6)
        rand_nams.add(num)
        if len(rand_nams) == 4:
            break
    rand_colors = [colors[i] for i in rand_nams]
    return [rand_colors]



def validate_guess(guessed_colors:list[str]) ->list[str] | None:
    flag = True
    for color in guessed_colors:
        if color.strip().lower() not in colors:
            flag = False
    if not flag:
        return None
    return [color.strip().lower() for color in guessed_colors ]





def score_guess(guessed_colors, secret_code):
    bulls = 0
    hits = 0
    for i in range(4):
        if guessed_colors[i] == secret_code[i]:
            bulls += 1
    for color in guessed_colors:
        if color in secret_code:
            hits += 1
    hits -= bulls

    return bulls, hits






