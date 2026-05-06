import sys
def solve():

    numTests = int(sys.stdin.readline())

    for c in range(numTests):
        maxTimeBomb,initialTimer,numTools = map(int,sys.stdin.readline().split())
        timeTools = list(map(int,sys.stdin.readline().split()))

        tempo_sobrevivido = initialTimer

        for t in timeTools:
            tempo_sobrevivido += min(t,maxTimeBomb - 1)

        print(tempo_sobrevivido)     
        
if __name__ == '__main__':
    solve()