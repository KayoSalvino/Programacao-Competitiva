import sys
def solve():
    crescimentoMinimo = int(sys.stdin.readline().strip())
    crescimentoPossiveis = list(map(int,sys.stdin.readline().split()))

    qtdMes = 0
    crescimentoAtual = 0

    crescimentoPossiveis.sort(reverse=True)

    for c in crescimentoPossiveis:

        if crescimentoAtual < crescimentoMinimo:
            crescimentoAtual += c
            qtdMes += 1
    
    if crescimentoAtual >= crescimentoMinimo:
        print(qtdMes)
    else:
        print(-1)
        
if __name__ == '__main__':
    solve()