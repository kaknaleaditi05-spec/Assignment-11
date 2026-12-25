def palindrome(num):
    original = num
    Reverse = 0


    while num > 0:
        Result = num % 10
        Reverse = (Reverse*10) + Result
        num = num//10
    if  original == Reverse:
        return True
    else: 
        return False

def main():
    value = int(input("Enter a value:"))

    Ans = palindrome(value)

    if Ans:
        print("palindrome")
    else:
        print("Not palindrome")


if __name__ =="__main__":
    main()