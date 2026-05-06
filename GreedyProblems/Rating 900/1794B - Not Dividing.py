import sys

def solve():
    # Ai+1 não pode ser divisivel por Ai
    # Ai Ai+1
    numTestes = int(sys.stdin.readline().strip())
    for i in range(numTestes):
        tamList = int(sys.stdin.readline().strip())
        listNums = list(map(int,sys.stdin.readline().split()))

        for k in range(tamList):
          
          if listNums[k] == 1:
             
             listNums[k] += 1

        for j in range(tamList - 1):
          
          if listNums[j+1] % listNums[j] == 0:
             
             listNums[j+1] += 1

          # impar par impar par impar
            
        
        print(*listNums)

if __name__ == '__main__':
    solve()