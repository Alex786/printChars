''' printChars.py '''

def printChars1(message):
    ''' Uses an index '''
    firstChar = True
    for i in range(len(message)):
        if firstChar:
            print(message[i], end='')
            firstChar = False
        else:
            print(f', {message[i]}', end='')
    print()

def printChars2(message):
    ''' Print using string iteration instead of usin an index '''
    firstChar = True
    for ch in message:
        if firstChar:
            print(ch, end='')
            firstChar = False
        else:
            print(f', {ch}', end='')
    print()

def main():
    s = input('enter a message: ')
    printChars1(s)
    printChars2(s)

main()
        