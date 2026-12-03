
# =====================================================
# ATIVIDADE 4 - ABSTRACAO EM PYTHON
# TEMA ESCOLHIDO: SISTEMA DE CALCULO DE FRETE
# =====================================================

from abc import ABC, abstractmethod


# CLASSE PAI ABSTRATA
class Transporte(ABC):

    # METODO CONCRETO - COMUM A TODAS AS CLASSES
    def iniciar_processo(self):
        print("Sistema central: iniciando calculo de frete...")

    # METODO ABSTRATO - CONTRATO OBRIGATORIO
    @abstractmethod
    def calcular_frete(self, distancia, peso):
        pass


# CLASSE FILHA 1 - CAMINHAO
class Caminhao(Transporte):

    def calcular_frete(self, distancia, peso):
        valor = (distancia * 5.00) + (peso * 0.50)

        print(f"Frete por Caminhao: R$ {valor:.2f}")


# CLASSE FILHA 2 - NAVIO
class Navio(Transporte):

    def calcular_frete(self, distancia, peso):
        valor = (distancia * 2.00) + (peso * 1.50)

        print(f"Frete por Navio: R$ {valor:.2f}")


# CLASSE FILHA 3 - DRONE
class Drone(Transporte):

    def calcular_frete(self, distancia, peso):

        if peso <= 2:
            valor = distancia * 20.00
            print(f"Frete por Drone: R$ {valor:.2f}")
        else:
            print("Frete nao autorizado: o Drone suporta "
                  "apenas cargas de ate 2 kg.")


# FUNCAO EXTERNA - PROCESSAMENTO EM LOTE
def processar_lote(lista_de_objetos, distancia, peso):

    for item in lista_de_objetos:

        item.iniciar_processo()

        item.calcular_frete(distancia, peso)

        print("-" * 40)


# =====================================================
# TESTES OBRIGATORIOS DA ATIVIDADE
# =====================================================

# 1. TENTATIVA DE INSTANCIAR A CLASSE ABSTRATA
# Descomente a linha abaixo para testar e provar que
# o Python impede a criacao de objetos da classe abstrata.

# objeto_generico = Transporte()


# 2. INSTANCIANDO AS CLASSES FILHAS

obj1 = Caminhao()
obj2 = Navio()
obj3 = Drone()


# 3. CRIANDO UM LOTE DE PROCESSAMENTO

lote = [obj1, obj2, obj3, obj1]


# 4. PROCESSANDO O LOTE - POLIMORFISMO E ABSTRACAO

print("\n--- INICIANDO PROCESSAMENTO EM LOTE ---\n")

processar_lote(lote, 100, 1.5)




# TESTANDO A VALIDACAO DE PESO DO DRONE

print("\n--- TESTANDO LIMITE DE PESO DO DRONE ---\n")

processar_lote([obj3], 100, 5)
