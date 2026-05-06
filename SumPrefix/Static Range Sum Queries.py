import sys
def solve():
    qtdValues,qtdQueries = map(int,sys.stdin.readline().split())
    listaValues = list(map(int,sys.stdin.readline().split()))
    prefixSum = [0]*(qtdValues+1)

    for i in range(qtdValues):
        prefixSum[i+1] = prefixSum[i] + listaValues[i]
    
    for j in range(qtdQueries):
        a,b = map(int,sys.stdin.readline().split())
        sum_A_B = prefixSum[b] - prefixSum[a-1]
        sys.stdout.write(str(sum_A_B) + '\n')
        
if __name__ == '__main__':
    solve()