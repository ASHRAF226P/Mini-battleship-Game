import random

GRID_SIZE = 5
SHIP_SIZES = [3, 2, 1]
TURNS = 6
HITS_TO_WIN = 2
WATER = "~"
SHIP = "S"
HIT = "X"
MISS = "O"
SCORE_FILE = "scores.txt"


def load_scores():
    scores = {}
    try:
        file = open(SCORE_FILE, "r")
        for line in file:
            parts = line.strip().split(",")
            if len(parts) == 3 and parts[1].isdigit() and parts[2].isdigit():
                scores[parts[0]] = [int(parts[1]), int(parts[2])]
        file.close()
    except OSError:
        pass
    return scores


def save_scores(scores):
    try:
        file = open(SCORE_FILE, "w")
        for name in scores:
            file.write(f"{name},{scores[name][0]},{scores[name][1]}\n")
        file.close()
    except OSError:
        print("ERROR: The score could not be saved.")


def ask_name():
    while True:
        name = input("What is your name? ").strip()
        if name == "":
            print("ERROR: The name cannot be empty.")
        elif "," in name:
            print("ERROR: Please do not use a comma in your name.")
        else:
            return name


def show_score(name, score):
    print(f"Score of {name}: {score[0]} win(s), {score[1]} loss(es)")


def show_instructions():
    print()
    print("HOW TO PLAY")
    print("- The computer hides 3 ships on a 5x5 board.")
    print("- The ships are 3, 2 and 1 boxes long (6 boxes in total).")
    print("- Ships lie flat or stand up, never slanted.")
    print("- To shoot, type the row number, then the column number.")
    print("- ~ is unknown, X is a hit, O is a miss.")
    print(f"- You have {TURNS} torpedoes. Hit {HITS_TO_WIN} ship boxes to win.")
    print("- Do not type letters, numbers outside 1 to 5, or the same box twice.")


def create_grid(size):
    grid = []
    for i in range(size):
        row = [  ]
        for j in range(size):
            row.append(WATER)
        grid.append(row)
    return grid


def place_ships(board):
    size = len(board)
    for length in SHIP_SIZES:
        placed = False
        while not placed:
            horizontal = random.choice([True, False])
            if horizontal:
                row = random.randint(0, size - 1)
                col = random.randint(0, size - length)
            else:
                row = random.randint(0, size - length)
                col = random.randint(0, size - 1)

            cells = []
            for i in range(length):
                if horizontal:
                    cells.append((row, col + i))
                else:
                    cells.append((row + i, col))

            free = True
            for r, c in cells:
                if board[r][c] != WATER:
                    free = False

            if free:
                for r, c in cells:
                    board[r][c] = SHIP
                placed = True


def print_board(board):
    print()
    print(  "  1 2 3 4 5")
    for i in range(len(board)):
        print(str(i + 1) + " " + " ".join(board[i]))


def get_number(word):
    while True:
        text = input(f"{word} (1-5): ").strip()

        try:
            number = int(text)
        except ValueError:
            print("ERROR: Please type numbers only.")
            continue

        if number < 1 or number > GRID_SIZE:
            print(f"ERROR: {word} must be between 1 and 5.")
        else:
            return number - 1


def get_valid_shot(display_board):
    while True:
        row = get_number("Row")
        col = get_number("Column")

        if display_board[row][col] != WATER:
            print("ERROR: You already shot there. Pick another box.")
        else:
            return row, col


def process_shot(solution_board, display_board, row, col):
    if solution_board[row][col] == SHIP:
        display_board[row][col] = HIT
        return True
    display_board[row][col] = MISS
    return False


def play_game():
    solution_board = create_grid(GRID_SIZE)
    display_board = create_grid(GRID_SIZE)
    place_ships(solution_board)
    turns_left = TURNS
    hits_remaining = HITS_TO_WIN
    game_over = False

    print_board(display_board)

    while not game_over:
        print(f"Torpedoes left: {turns_left} | Hits needed to win: {hits_remaining}")
        row, col = get_valid_shot(display_board)
        turns_left -= 1
        hit = process_shot(solution_board, display_board, row, col)
        print_board(display_board)

        if hit:
            hits_remaining -= 1
            print("HIT!")
        else:
            print("Miss.")

        if hits_remaining == 0:
            print("YOU WIN! You got enough hits.")
            game_over = True
        elif turns_left == 0:
            print("GAME OVER. You ran out of torpedoes. The ships were here:")
            print_board(solution_board)
            game_over = True

    return hits_remaining == 0


def ask_play_again():
    while True:
        answer = input("Do you want to continue? (y = yes / n = no): ").strip().lower()
        if answer == "y" or answer == "yes":
            return True
        if answer == "n" or answer == "no":
            return False
        print("ERROR: Please type y or n.")


def main():
    print("=== MINI BATTLESHIP ===")
    name = ask_name()
    key = name.lower()
    scores = load_scores()

    if key in scores:
        print(f"Welcome back, {name}!")
    else:
        print(f"Welcome, {name}!")
        scores[key] = [0, 0]
    show_score(name, scores[key])
    show_instructions()

    playing = True
    while playing:
        if play_game():
            scores[key][0] += 1
        else:
            scores[key][1] += 1
        save_scores(scores)
        show_score(name, scores[key])
        playing = ask_play_again()

    print(f"Thanks for playing, {name}!")
    show_score(name, scores[key])


main()
