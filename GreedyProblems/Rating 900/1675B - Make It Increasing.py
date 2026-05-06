import sys
def solve():
    numTest = int(sys.stdin.readline())
    for i in range(numTest):
        numIntergers = int(sys.stdin.readline())
        listIntergers = list(map(int,sys.stdin.readline().split()))
        qtdOper = 0

        for j in range(numIntergers-1,0,-1):
            elementoDir = listIntergers[j]
            elementoEsq = listIntergers[j-1]
        

            while(elementoEsq >= elementoDir):
                elementoEsq = elementoEsq // 2
                listIntergers[j-1] = elementoEsq
                qtdOper += 1

                
                if elementoDir == 0:
                    qtdOper = -1
                    break

            if qtdOper == -1:
                break
    
        sys.stdout.write(str(qtdOper) + '\n')



if __name__ == '__main__':
    solve()