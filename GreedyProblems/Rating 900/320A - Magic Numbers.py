import sys
def isMagicNumber():
    numeroString = sys.stdin.readline().strip()
    tamString = len(numeroString)
    tem444 = "444"  in numeroString
    naoComecaComUm = numeroString[0] != '1'
    res = "YES"
    for i in range(tamString):

        if naoComecaComUm or tem444 or (numeroString[i] != '1' and numeroString[i] != '4'): 
            res = "NO"
            break
                
    print(res)





if __name__ == '__main__':
    isMagicNumber()