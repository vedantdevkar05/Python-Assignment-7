count = 0

def update():
    global count
    count = count + 1

def main():
    update()
    update()
    print("Count:", count)

if __name__ == "__main__":
    main()

