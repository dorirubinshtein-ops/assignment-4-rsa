
import pprint

def getWordPattern(word):
    big_d = {}
    i = 0
    pattern_str = ""  # ✅ Don't overwrite built-in names like `str`

    for char in word:
        if char not in big_d:
            big_d[char] = str(i)
            i += 1
        pattern_str += big_d[char] + "."
    return pattern_str[:-1]  # remove trailing dot



def main():
    allPatterns = {}
    fo = open('dictionary.txt', 'r')
    wordList = fo.read().split('\n')
    fo.close()
    for word in wordList:
        pattern = getWordPattern(word)

        if pattern not in allPatterns:
            allPatterns[pattern] = [word]
        else:
            allPatterns[pattern].append(word)
    fo = open('wordPattern.py', 'w')
    fo.write('allPatterns = ')
    fo.write(pprint.pformat(allPatterns))
    fo.close()
if __name__ == '__main__':
    main()


