import sys
def solve():
    _ = sys.stdin.readline()
    listaCoins = list(map(int,sys.stdin.readline().split()))
    listaCoins.sort(reverse=True)
    somaTotal = sum(listaCoins)
    minhaSoma = 0
    qtd = 0
    for c in listaCoins:
        minhaSoma += c
        qtd += 1
        if minhaSoma > somaTotal/2:
            break
    
    print(qtd)

if __name__ == '__main__':
    solve()