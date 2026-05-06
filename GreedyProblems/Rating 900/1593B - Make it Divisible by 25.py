import sys

def solve():
    numTestes = int(sys.stdin.readline().strip())
    for i in range(numTestes):
        num = sys.stdin.readline().strip()
        targets = ["00","25","50","75"]
        ans = float('inf')
        pos = len(num) - 1
        for target in targets:
            qtdRemocoes = 0
            pos = len(num) - 1

            while pos >= 0 and num[pos] != target[1]:
                pos -= 1
                qtdRemocoes += 1
            
            if pos < 0:
                continue
            
            pos -= 1

            while pos >= 0 and num[pos] != target[0]: 
                pos -= 1
                qtdRemocoes += 1

            if pos < 0:
                continue

            ans = min(ans,qtdRemocoes)

        sys.stdout.write(str(ans) + '\n')

if __name__ == '__main__':
    solve()