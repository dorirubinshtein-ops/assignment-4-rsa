import threading
import time
import sys

def ChocolateBar():
    start_time = time.time()
    elapsed_time = 0
    while elapsed_time < 2:
        elapsed_time = time.time() - start_time
    print("Chocolate Bar made!")

def ChocolateShake():
    start_time = time.time()
    elapsed_time = 0
    while elapsed_time < 6:
        elapsed_time = time.time() - start_time
    print("Chocolate Shake made!")

def ChocolatePudding():
    start_time = time.time()
    elapsed_time = 0
    while elapsed_time < 2:
        elapsed_time = time.time() - start_time
    print("Chocolate Pudding made!")

def ChocolateBamba():
    start_time = time.time()
    elapsed_time = 0
    while elapsed_time < 2:
        elapsed_time = time.time() - start_time
    print("Chocolate Bamba made!")

def main():
    options = {
        1: ChocolateBar,
        2: ChocolateShake,
        3: ChocolatePudding,
        4: ChocolateBamba,
        0: sys.exit
    }
    while True:
        try:
            inpt = int(input("Enter a number (1-4 to make a treat, 0 to exit): "))
            if inpt in options:
                t = threading.Thread(target=options[inpt])
                t.start()
                # Optionally remove the join to allow simultaneous threads
                # t.join()
            else:
                print("Invalid input. Please enter a number between 0 and 4.")
        except ValueError:
            print("Please enter a valid number.")

if __name__ == "__main__":
    main()
