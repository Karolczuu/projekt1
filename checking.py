#A - wylosowana lista
#B - lista użytkownika
def checking(A, B):

    #deklarowanie kolorów do printowania
    RESET = '\033[0m'
    GREEN = '\033[32m'
    YELLOW = '\033[93m'
    RED = '\033[91m'

    #resetowanie koloru
    print(RESET) 

    pozostale = A.copy()

    for i in range(len(A)):
        if B[i] == A[i]: #Dobre mejsce na liście
            print(GREEN, B[i], RESET, end=" ")
            pozostale.remove(B[i])
        elif B[i] in A and B[i] != A[i]: #Złe miejsce ale liczba istnieje w liście
            print(YELLOW, B[i], RESET, end=" ")
            if B[i] in pozostale:
                pozostale.remove(B[i])
        else:       #Złe wszystko
           print(RED, B[i], RESET, end=" ")
