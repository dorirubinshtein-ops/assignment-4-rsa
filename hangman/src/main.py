def main():
    print(r"""Welcome to the game Hangman
        _    _
       | |  | |
       | |__| | __ _ _ __   __ _ _ __ ___   __ _ _ __
       |  __  |/ _' | '_ \ / _' | '_ ' _ \ / _' | '_ \
       | |  | | (_| | | | | (_| | | | | | | (_| | | | |
       |_|  |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                            __/ |
                           |___/""")
    fp = file_path = input("Enter file path: ").strip('"')
    index = int(input("Enter index:"))
    letters_guessed =[]
    word = choose_word(fp,index)
    print("Let's start!")
    mistakes =0
    hangman = [r"    x-------x",r"""    x-------x
    |
    |
    |
    |
    |""",r"""    x-------x
    |       |
    |       0
    |
    |
    |""",r"""    x-------x
    |       |
    |       0
    |      /|\
    |
    |""",r"""    x-------x
    |       |
    |       0
    |      /|\
    |      /
    |""",r"""    x-------x
    |       |
    |       0
    |      /|\
    |      / \
    |"""]
    print(hangman[0])
    while not check_win(word,letters_guessed) and mistakes<len(hangman)-1:
        l=input("Guess a letter:").lower()
        while not try_update_letter_guessed(l,letters_guessed):
            l=input("Guess a letter:").lower()
        if l in word:
            print(show_hidden_word(word,letters_guessed))
        else:
            print(":(")
            mistakes += 1
            print(hangman[mistakes])
            print(show_hidden_word(word,letters_guessed))
        print(mistakes)
    if mistakes<len(hangman)-1:
        print("YOU WIN!")
    else:
        print("YOU LOSE!")
        print("The word was:", word)




def check_win(secret_word, old_letters_guessed):
    return not any(letter not in old_letters_guessed for letter in secret_word)


def show_hidden_word(secret_word, old_letters_guessed):
    return " ".join([letter if letter in old_letters_guessed else "_" for letter in secret_word])


def check_valid_input(letter_guessed, old_letters_guessed):
    return letter_guessed not in old_letters_guessed and letter_guessed.upper() != letter_guessed and len(letter_guessed) == 1


def try_update_letter_guessed(letter_guessed, old_letters_guessed):
    return bool((check_valid_input(letter_guessed, old_letters_guessed) and not old_letters_guessed.append(letter_guessed.lower())) or print("X") or print(*(old_letters_guessed), sep=" "))


def choose_word(file_path, index):
    return open(file_path).read().split()[index]


if __name__ == "__main__":
    main()
