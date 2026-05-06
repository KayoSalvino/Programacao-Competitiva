
# 4 6
# 5 7 10 10 12 22
import sys
def solve():
    n,m = map(int,sys.stdin.readline().split())
    listaQtdPeçasPuzzles = list(map(int,sys.stdin.readline().split()))
    listaQtdPeçasPuzzles.sort()

    menorDiff = float('inf')

    for i in range(m - n + 1):
        diffAtual = listaQtdPeçasPuzzles[i + n - 1] - listaQtdPeçasPuzzles[i]
        
        if diffAtual < menorDiff:
            menorDiff = diffAtual
            
    print(menorDiff)

if __name__ == '__main__':
    solve()