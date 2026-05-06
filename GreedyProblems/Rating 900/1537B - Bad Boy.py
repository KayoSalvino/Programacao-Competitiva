import sys

def solve():
    numTestes = int(sys.stdin.readline())
    for i in range(numTestes):
        qtdLinha,qtdColuna,antonLinha,antonColuna = map(int,sys.stdin.readline().split())
        sys.stdout.write(f"1 1 {str(qtdLinha)} {str(qtdColuna)}\n")


if __name__ == '__main__':
    solve()