a = 100  # Global variable

def display():
    b = 50  # Local variable
    print("Local variable:", b)
    print("Global variable:", a)

def main():
    display()
    print("Global variable:", a)

if __name__ == "__main__":
    main()
