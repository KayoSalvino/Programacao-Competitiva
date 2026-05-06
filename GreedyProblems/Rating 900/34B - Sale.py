import sys

def solve():

    n,m = map(int, sys.stdin.readline().split())
    listaPrecoTVs = list(map(int,sys.stdin.readline().split()))
    listaPrecoTVs.sort()

    earnBob = 0
    for i in range(m):
        precoTV = listaPrecoTVs[i]

        if precoTV < 0:
            earnBob += abs(precoTV)

    # Alternativamente: earnBob = sum(abs(x) for x in listaPrecoTVs[:m] if x < 0)

    print(earnBob)




if __name__ == '__main__':
    solve()