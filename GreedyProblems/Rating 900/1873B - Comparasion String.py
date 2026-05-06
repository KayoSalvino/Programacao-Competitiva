import sys

def solve():
    numTestes = int(sys.stdin.readline())
    for i in range(numTestes):
        tamString = int(sys.stdin.readline())
        stringS = sys.stdin.readline()

        blocoAtualCharConsecIguais = 1
        blocoMaiorCharConsecIguais = 1
        for j in range(tamString-1):
            isConsecutivosIguais = stringS[j+1] == stringS[j]

            if isConsecutivosIguais:
                blocoAtualCharConsecIguais += 1

            else:
                blocoAtualCharConsecIguais = 1
            
            blocoMaiorCharConsecIguais = max(blocoMaiorCharConsecIguais,blocoAtualCharConsecIguais)

        print(blocoMaiorCharConsecIguais + 1)

if __name__ == '__main__':
    solve()