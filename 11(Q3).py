def sum(num):
    sum = 0
    while num != 0:
        sum = sum + (num % 10)
        num = num//10
    return sum

def main():
    value = int(input("Enter a value :"))

    Result = sum(value)

    print("Sum of the digits is:",Result)
    
if __name__ =="__main__":
    main()