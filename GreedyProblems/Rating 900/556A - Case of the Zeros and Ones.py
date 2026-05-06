import sys

def solve():
    tamString = int(sys.stdin.readline())
    stringZerosOnes = sys.stdin.readline().strip()

    qtdZero = 0
    qtdUm = 0
    # qtdZero = stringZerosOnes.count('0')
    # qtdUm = stringZerosOnes.count('1')
    
    for c in stringZerosOnes:
        if c == '0':
            qtdZero += 1
        else:
            qtdUm += 1

    tamStringRestante = tamString - 2*min(qtdZero,qtdUm)
    print(tamStringRestante)



if __name__ == '__main__':
    solve()
