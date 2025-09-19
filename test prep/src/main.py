import pygame


def main():
    print(And(True, False))
    print(Or(True, False))
    print(XOR(True, True))
    print(NAND(True, False))
    fizzbuzzzbizz()
    print(lowercase("awWDADAWDAWJujdwqiu"))
    print(flip("abcdefg"))
    print(reversewords("abcd efg hijk"))
    print(check_mail("idk@gmail.cyber"))
    print(Max([8, 4, 3, 12, 3]))
    print(avg([8, 4, 3, 12, 3]))
    print(even_only([8, 4, 3, 12, 3]))
    print(odd_index([8, 4, 3, 12, 3]))
    print(only_minimum([8, 4, 3, 12, 3]))
    printfile("idk.txt")
    print_lines("rfwefewrferf.txt")
    print_n_lines("rfwefewrferf.txt", 3)
    print_n_last_lines("rfwefewrferf.txt", 5)
    switch_files("rfwefewrferf.txt", "idk.txt")
    add_others_data("rfwefewrferf.txt", "idk.txt")
    print(Sort([8, 4, 3, 12, 3]))
    print(sumdig(987))
    print(listinlist([1, 2, 3, 8, 9], [13, 15, 22, 11], [2, 1, 1, 1, 3]))
    print(on_off("idk.txt"))
    print(whole_sqrt(98))
    print(ab("popopo abaaa acaaa qqazf"))
    print(sum_n([1, 2, 3, 4, 5, 6, 7, 8, 9, 1, 2, 3, 1, 33, 21, 2], 8))
    print(biggest_divider(89, 21))
    print(num_to_binary(71))
    print(factorial(7))
    print(fibonacci_n(7))


def And(b1, b2):
    return b1 & b2


def Or(b1, b2):
    return b1 | b2


def XOR(b1, b2):
    return (b1 | b2) & ((not b1) | (not b2))


def NAND(b1, b2):
    return not (b1 & b2)


def fizzbuzzzbizz():
    for i in range(50):
        text = ""
        if i % 3 == 0:
            text = "fizz"
        if i % 5 == 0:
            text += "buzz"
        if i % 7 == 0 and i % 5 != 0:
            text += "bizz"
        if len(text) == 0:
            print(i)
        else:
            print(text)


def lowercase(text):
    return text.lower()


def flip(text):
    return text[::-1]


def reversewords(text):
    prev = 0
    text += " "
    text = " " + text
    new = ""
    for i in range(len(text)):
        if text[i] == " ":
            new += text[i:prev:-1]
            prev = i
    return new


def check_mail(text):
    shtrudel = -1
    dot = -1
    for i in range(len(text)):
        if text[i] == "@":
            if shtrudel == -1:
                shtrudel = i
            else:
                return False
        elif text[i] == ".":
            if dot == -1:
                dot = i
            else:
                return False
        elif not ((text[i] >= '0' and text[i] <= '9') or (text[i].lower() >= 'a' and text[i].lower() <= 'z')):
            return False
    if dot == -1 or shtrudel == -1 or shtrudel >= dot - 1:
        return False
    if (text[dot + 1:dot + 4] == "com" and len(text) == dot + 4) or (
            text[dot + 1:dot + 6] == "cyber" and len(text) == dot + 6):
        return True
    return False


def password_check(text):
    if len(text) < 6 or len(text) > 12:
        return False
    a = 0
    b = 0
    c = 0
    for char in text:
        if char >= 'A' and char <= 'Z':
            a += 1
        elif char >= '0' and char <= '9':
            b += 1
        elif (not (char >= 'a' and char <= 'z')) and char != '\n':
            c += 1
    if a >= 1 and b >= 1 and c >= 1:
        return True
    return False


def Max(list):
    return max(list)


def avg(list):
    sum = 0
    for thing in list:
        sum += thing
    return sum / len(list)


def even_only(list):
    new = []
    for dig in list:
        if dig % 2 == 0:
            new.append(dig)
    return new


def odd_index(list):
    new = []
    for i in range(len(list)):
        if i % 2 == 1:
            new.append(list[i])
    return new


def only_minimum(list):
    Min = min(list)
    for i in range(len(list)):
        if list[i] != Min:
            list[i] = 0
    return list


def printfile(path):
    with open(path, "r") as f:
        print(f.read())


def print_lines(path):
    with open(path, "r") as f:
        print(sum(1 for line in f))  # cooler way then reg len(f.readlines


def print_n_lines(path, n):
    with open(path, "r") as f:
        for i, line in enumerate(f):
            if i < n:
                print(line, end='')
            else:
                return


def print_n_last_lines(path, n):
    with open(path, "r") as f:
        lines = f.readlines()
        for line in lines[sum(1 for line in lines) - n::]:
            print(line, end='')


def switch_files(path1, path2):
    f1 = open(path1, "r+")
    f2 = open(path2, "r+")
    f1lines = f1.read()
    f2lines = f2.read()
    f1.seek(0)
    f2.seek(0)
    f1.write(f2lines)
    f2.write(f1lines)
    f1.close()
    f2.close()
def find_guttam(dict):
    for key in  dict.keys():
        if key=="guttam":
            return dict[key]
    return None
def add_others_data(path1, path2):
    f1 = open(path1, "r+")
    f2 = open(path2, "r")
    f1.seek(0, 2)
    f1.write(f2.read())
def flipfiles(f1):
    f1= open(f1, 'r+')
    lines1= f1.readlines()
    lines1.reverse()
    f1.seek(0)
    f1.write("\n".join(lines1))

def Sort(list):
    list.sort()
    return list


def sumdig(a):
    sum = 0
    for i in range(a.len):
        sum += a % 10
        a // 10
    return sum
def compcasing(f1,f2):
    with open(f1,"r")as f1 ,open(f2,"r") as f2:
        return f1.read().lower()==f2.read().lower()


def listinlist(list):
    avg = 0
    avgs = []
    avgs1 = []
    for i in range(len(list)):
        for j in range(len(list[i])):
            avg += list[i][j]
        avg /= len(list[i])
        avgs.append(avg)
        avgs1.append(avg)
    Sort(avgs)
    new = []
    for i in range(len(avgs)):
        for j in range(len(avgs)):
            if avgs1[j] == avgs[i]:
                avgs1[j] = i
                break
    for i in range(len(avgs)):
        new.append(list[avgs1[i]])
    return new


def on_off(path):
    with open('file.txt', 'r+') as file:
        filedata = file.read()
        filedata = filedata.replace('OFF', 'ON')
        file.write(filedata)


def whole_sqrt(a):
    for i in range(a + 1):
        if (i ** 2 >= a):
            return i
    return "error"


def ab(s):
    prev = 0
    s = s + " "
    list = []
    for i in range(len(s)):
        if s[i] == " ":
            list.append(s[prev:i])
            prev = i + 1
    list.sort()
    return ' '.join(list)

def list_in_list(l,x):
    for list in l:
        list.append(x)

def sum_n(list, n):
    new = []
    for i in range(len(list)):
        for j in range(len(list)):
            if list[i] + list[j] == n and j != i:
                if list[i] >= list[j]:
                    new.append([list[i], list[j]])

                else:
                    new.append([list[j], list[i]])
    newer = [new[0]]
    idk = False
    for i in range(len(new)):
        for j in range(len(newer)):
            if newer[j] == new[i]:
                idk = True
        if not idk:
            newer.append(new[i])
        idk = False

    return newer


def biggest_divider(a, b):
    biggest = 0
    if a < 0 or b < 0:
        return "less then zero??? cmon"
    if a == b:
        return a
    if a > b:
        c = a
        a = b
        b = c
    for i in range(a + 1):
        if i != 0 and a % i + b % i == 0:
            biggest = i
    return biggest


def num_to_binary(a):
    # also return bin(a)[2:] but cool recursion
    if a == 0:
        return "0"
    if a == 1:
        return "1"
    return num_to_binary(a // 2 + a % 2) + str(a % 2)


def factorial(a):
    if a == 0:
        return 1
    return a * factorial(a - 1)


def fibonacci_n(n):
    if n == 0 or n ==1:
        return 1
    return fibonacci_n(n - 2) + fibonacci_n(n - 1)


if __name__ == "__main__":
    f= open("weightsec.txt","r")
    # print(
    #     "Were no strangers to love You know the rules and so do I (do I) A full commitments what Im thinking of You wouldnt get this from any other guy \n I just wanna tell you how Im feeling Gotta make you understand \n Never gonna give you up Never gonna let you down Never gonna run around and desert you Never gonna make you cry Never gonna say goodbye Never gonna tell a lie and hurt you \n Weve known each other for so long Your hearts been aching, but youre too shy to say it (say it) Inside, we both know whats been going on (going on) We know the game and were gonna play it And if you ask me how Im feeling Dont tell me youre too blind to see \n Never gonna give you up Never gonna let you down Never gonna run around and desert you Never gonna make you cry Never gonna say goodbye Never gonna tell a lie and hurt you Never gonna give you up Never gonna let you down Never gonna run around and desert you Never gonna make you cry Never gonna say goodbye Never gonna tell a lie and hurt you \n Weve known each other for so long Your hearts been aching, but youre too shy to say it (to say it) Inside, we both know whats been going on (going on) We know the game and were gonna play it \n I just wanna tell you how Im feeling Gotta make you understand \n Never gonna give you up Never gonna let you down Never gonna run around and desert you Never gonna make you cry Never gonna say goodbye Never gonna tell a lie and hurt you \n Never gonna give you up Never gonna let you down Never gonna run around and desert you Never gonna make you cry Never gonna say goodbye Never gonna tell a lie and hurt you \n Never gonna give you up Never gonna let you down Never gonna run around and desert you Never gonna make you cry Never gonna say goodbye \n Never gonna tell a lie and hurt you")
    # sf = "idk.mp3"
    # pygame.mixer.init()
    # pygame.mixer.music.load(sf)
    # pygame.mixer.music.play()
    # screen = pygame.display.set_mode((700, 500))
    # img = pygame.image.load("צילום מסך 2024-09-13 225157.png")
    # screen.blit(img, (0, 0))
    # clock = pygame.time.Clock()
    # while True:
    #     pygame.display.flip()
    #     clock.tick(60)
    # main()
    # print(find_guttam({'guttam':1,"hello":4}))
    print(compcasing("babysec.txt","weightsec.txt"))