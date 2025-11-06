def isEven(number): 
    return number % 2 == 0

def isOdd(number): 
    return not isEven(number)

if __name__ == "__main__":
    if isEven(10):
        print('Even!')
    else:
        print('Odd!')
        