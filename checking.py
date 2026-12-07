# A - wylosowana lista
# B - lista użytkownika
def checking(A, B):

    # deklarowanie kolorów do printowania
    RESET = '\033[0m'
    GREEN = '\033[32m'
    YELLOW = '\033[93m'
    RED = '\033[91m'

    pozostale = A.copy()

    for i in range(len(A)):
        if B[i] == A[i]:
            pozostale.remove(B[i])

    for i in range(len(A)):
        if B[i] == A[i]:
            # Dobre miejsce na liście
            print(GREEN + str(B[i]) + RESET, end=" ")
        elif B[i] in pozostale:
            # Złe miejsce, ale liczba jeszcze jest dostępna w wylosowanej liście
            print(YELLOW + str(B[i]) + RESET, end=" ")
            pozostale.remove(B[i])
        else:
            # Złe wszystko (lub brak wolnych wystąpień tej liczby)
            print(RED + str(B[i]) + RESET, end=" ")

    print()