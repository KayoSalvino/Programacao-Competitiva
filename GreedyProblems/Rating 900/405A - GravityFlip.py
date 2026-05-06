import sys
def solve():
    _ = sys.stdin.readline()
    numBlocosColuna = list(map(int,sys.stdin.readline().split()))
    numBlocosColuna.sort()

    print(*numBlocosColuna) # Desempacota a lista, exemplo: lista = [1,2,3] --> *lista = 1 2 3 
    # sys.stdout.write NÃO adiciona quebra de linha automaticamente, 
    # então concatenamos um "\n" no final.

    '''Antes do * se popularizar no print(), esta era a forma "Pythonica" padrão. O método .join() junta 
       elementos de uma lista usando uma string como separador (neste caso, um espaço " ").

O detalhe crucial: .join() só aceita listas de strings. 
Como nossa lista blocos tem números inteiros, precisamos convertê-los para string
primeiro usando o map().'''

sys.stdout.write(" ".join(map(str, blocos)) + "\n")
if __name__ == '__main__':
    solve()