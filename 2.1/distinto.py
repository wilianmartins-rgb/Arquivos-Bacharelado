def solve(meta, inf, sup):

    chocolate = 0
    acumulado = 0
    idx = 0
    idx_max = sup-inf

    lista = [i for i in range(inf, sup+1)]

    while True:

        if acumulado >= meta: 
            break

        acumulado += lista[idx]
        chocolate +=1 
        idx += 1

        if idx-1 == idx_max: 
            break

    return chocolate



repetir = int(input())

for _ in range(repetir):
    meta, inf, sup = map(int, input().split())
    print(solve(meta, inf, sup))
