import sys

def solve():

    numTestes = int(sys.stdin.readline())

    for i in range(numTestes):
        numProblems, maxDiff = map(int,sys.stdin.readline().split())
        dificuldadeDosProblemas = list(map(int,sys.stdin.readline().split()))

        dificuldadeDosProblemas.sort()
        tamBlocoAtual = 1
        tamMaiorBloco = 1

        for e in range(numProblems-1):

            diffAtual = abs(dificuldadeDosProblemas[e+1] - dificuldadeDosProblemas[e])

            if diffAtual <= maxDiff:
                tamBlocoAtual += 1
 
            else:
                tamBlocoAtual = 1

            tamMaiorBloco = max(tamMaiorBloco,tamBlocoAtual)

        minRemocoes = numProblems - tamMaiorBloco
    
        print(minRemocoes)
       

if __name__ == '__main__':
    solve()