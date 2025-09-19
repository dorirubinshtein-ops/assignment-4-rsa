class BigThing():
    def __init__(self, idk=0):
        self._idk = idk

    def size(self):
        if isinstance(self._idk, int):
            return self._idk
        if isinstance(self._idk, (str, list, dict)):
            return len(self._idk)


class BigCat(BigThing):
    def __init__(self, name, weight):
        super().__init__(weight)
        self.name = name

    def size(self):
        if (self._idk > 20):
            return "very fat"
        elif (self._idk > 15):
            return "fat"
        elif (self._idk > 0):
            return "OK"
        return "are you sure the weight is correct?"


def main():
    a = BigCat("jack", 12)
    print(a.size())


if __name__ == "__main__":
    main()
