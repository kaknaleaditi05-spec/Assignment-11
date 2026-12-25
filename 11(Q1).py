def chkPrime(Num):
    for i in range (2,Num):
        if (Num % i == 0):
            print("it is not a prime number")

            break
    else:
        print("It is a prime number")

def main():
    value = int(input("Enter a value:"))

    chkPrime(value)

if __name__ =="__main__":
    main()