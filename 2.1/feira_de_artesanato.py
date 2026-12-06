quant, tipo = map(int, input().split())

tipos = list(map(int, input().split()))

precos = list(map(int, input().split()))

clientes = int(input())

pessoas = list(map(int, input().split()))


class feira:

    def __init__(self, numero, lista, quantidade = 1):

        self.numero = numero
        self.lista = lista
        self.quantidade = quantidade

    def adicionar(self, numero):

        self.lista.append(numero)
        self.quantidade += 1

    def comprar(self):

         if self.quantidade > 0:

            self.quantidade -= 1

            return self.lista.pop()
        
         return 0


def menor(dicionario):
        
        indice = None
        menor = float('inf')

        for item in sorted(dicionario):
             if dicionario[item].quantidade > 0 and dicionario[item].lista[-1] < menor:
                  menor = dicionario[item].lista[-1]
                  indice = item

        return dicionario[indice].comprar() if indice is not None else 0


objetos = {}

for i in range(quant):
    if tipos[i] not in objetos:
        objetos[tipos[i]] = feira(tipos[i], [precos[i]])
    else:
       objetos[tipos[i]].adicionar(precos[i])

for item in objetos:
     objetos[item].lista.sort(reverse = True)


def solve(clientes, pessoas,dicionario):

     vendas = 0

     for i in range(clientes):

          if pessoas[i] == 0:
               vendas += menor(dicionario)

          elif pessoas[i] in dicionario:
               vendas += dicionario[pessoas[i]].comprar()

          else:
               vendas += 0

     return vendas



resposta = solve(clientes, pessoas, objetos)
print(resposta)