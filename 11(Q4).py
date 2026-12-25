def reverse(n):
     reverse = 0

     while (n>0):
         No = n % 10
         reverse = (reverse*10) +No
         n = n//10
     return reverse

def main():
    value = int(input("Enter a number:"))

    Result = reverse(value)

    print ("Reverse Value is:",Result)

if __name__ =="__main__":
    main()