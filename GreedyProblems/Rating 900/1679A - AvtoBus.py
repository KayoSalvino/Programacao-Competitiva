import sys
import math
def sol():
    
    numTestes = int(sys.stdin.readline().strip())
    for i in range(numTestes):
        totalRodas = int(sys.stdin.readline().strip())
        
        if totalRodas % 2 == 1 or totalRodas < 4:
            sys.stdout.write(str(-1) + '\n')
        else:
            minimoBus = (totalRodas+5)//6
            maximoBus = totalRodas // 4


        
            sys.stdout.write(f"{int(minimoBus)} {int(maximoBus)}\n")
        
            

if __name__ == '__main__':
    sol()