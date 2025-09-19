import time
from base64 import b64encode, b64decode
def main():
    f = open("C:\\Users\\USER\\Downloads\\Bits and basics\\Task for students\\Task1\\files\\values_to_ascii",'r')
    new = open("C:\\Users\\USER\\Downloads\\Bits and basics\\Task for students\\Task1\\results\\values_to_ascii",'w')
    for i,line in enumerate(f):
        new.write(chr(int(line))+"\n")



def divide_chunks(l, n):
    for i in range(0, len(l), n):
        yield l[i:i + n]
if __name__ == '__main__':
    main()
    print("loading",end="")
    for i in range(5):
        time.sleep(1)
        print(".",end="")
    print("done!")