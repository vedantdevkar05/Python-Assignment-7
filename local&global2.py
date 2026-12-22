total = 0

def addition(no1, no2):
    global total
    total = no1 + no2

def main():
    addition(10, 20)
    print("Total:", total)

if __name__ == "__main__":
    main()
