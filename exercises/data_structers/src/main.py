import pygame


class Wheel:
    def __init__(self, radius, air_pressure):
        self.radius = float(radius)
        self.air_pressure = int(air_pressure)


class Vehicle:
    def __init__(self, brand, wheels):
        self.brand = str(brand)
        self.wheels = wheels

    def honk(self):
        print(" Honk!")


class Car(Vehicle):
    def __init__(self, brand, fuel, wheels):
        super().__init__(brand, wheels)
        self.fuel = int(fuel)

class bicycle(Vehicle):
    def __init__(self, brand, wheels, height):
        super().__init__(brand, wheels)
        if height < 1 or height > 2:
            exit()

    def honk(self):
        print(" Bing!")


def main():
    print(max_tuple((1, 2, 3, 4)))
    print(add_first_tuple((1, 2, 3)))
    print(tuple_to_list((1, 2, 3)))
    print(flip_tuple((1, 2, 3)))
    print(s_to_tuple("wadawd"))
    print(sum_d({1: 2, 2: 3, 3: 4, 4: 5}))
    print(add_hello_d({1: 2, 2: 3, 3: 4, 4: 5, "hello": 5}))
    print(remove_d({1: 2, 2: 3, 3: 4, 4: 5, "hello": 5}, 1))
    t = ()
    print(is_empty_d(t))
    print(value_to_key({1: 2, 2: 3, 3: 4, 4: 5, "hello": 5}))
    print(are_same({1: 2, 2: 2, 3: 3}))
    print(flip_keys_vals({1: 4, 2: 2, 3: 3}))
    print(lists_to_dict([1, 2, 3, 4, 5], [6, 7, 8, 9, 0]))
    print(what_is_this_at_this_point([1, 2, 3, 4, 5, 6, 7]))
    print(list_list_list_list_list_list_list_list_list_list_list_list_list([1, 2, 3, 4, 5, 6, 7]))


def max_tuple(t):
    return max(t)


def add_first_tuple(t):
    return t + (t[0],)


def tuple_to_list(t):
    list = []
    for i in range(len(t)):
        list.append(t[i])
    return list


def flip_tuple(t):
    return t[::-1]


def s_to_tuple(s):
    return tuple(char for i, char in enumerate(s))


def sum_d(d):
    return sum(d.values())


def add_hello_d(d):
    if 'hello' in d.keys():
        d["hello"] = 5
        return True
    return False


def remove_d(d, key):
    d.pop(key)
    return d


def is_empty_d(d):
    b = ()
    return b == d


def value_to_key(d):
    for i, key in enumerate(d):
        d[key] = key
    return d


def del_copies(d):
    to_del = []
    vals = []
    b = True
    for i, key in enumerate(d):
        for i in range(len(vals)):
            if vals[i] == d[key]:
                to_del.append(key)
                b = False
        if b:
            vals.append(d[key])
        b = True
    for i in range(len(to_del)):
        del d[to_del[i]]
    return d
    for i in range(len(to_del)):
        del d[to_del[i]]
        d[to_del[i]] = vals[i]
    return d


def are_same(d):
    v = list(d.values())
    for i in range(len(v)):
        if v[i] != v[0]:
            return False
    return True


def flip_keys_vals(d):
    v = list(d.values())
    k = list(d.keys())
    d1 = {}
    for i in range(len(d)):
        d1[v[i]] = k[i]
    return d1


def lists_to_dict(l1, l2):
    if len(l1) != len(l2):
        return "No"
    d = {}
    for i in range(len(l1)):
        d[l1[i]] = l2[i]
    return d


def odd_list(l):
    return [num for num in l if num % 2 != 0]


def seven_dividable(l):
    return [num for num in l if num % 7 == 0]


def multiply_10(l):
    return [num * 10 for num in l]


def twice(l):
    return [num for num in l] + [num for num in l]


def sec_num(l):
    return [num for i, num in enumerate(l) if i % 2 == 1]


def what_is_this_at_this_point(l):  # chef's kiss
    return [(l[i] + l[i - 1] + l[i + 1]) / 3 for i in range(1, len(l) + 1) if i > 1 or (not l.insert(0, 0) and not l.append(0))]  # insert and append return None which is false


def list_list_list_list_list_list_list_list_list_list_list_list_list(l):
    return [l for i in range(len(l))]


if __name__ == "__main__":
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
    main()
