
# ATIVIDADE - CLASSES E OBJETOS

# CRIANDO A CLASSE CARRO
class Carro:

    # CONSTRUTOR
    def __init__(self, marca, modelo, ano, cor, velocidade):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
        self.cor = cor
        self.velocidade = velocidade

    # METODO 1 - ACELERAR
    def acelerar(self, aumento):
        self.velocidade += aumento
        print(f"O {self.modelo} acelerou para {self.velocidade} km/h.")

    # METODO 2 - FREAR
    def frear(self, reducao):
        self.velocidade -= reducao

        if self.velocidade < 0:
            self.velocidade = 0

        print(f"O {self.modelo} reduziu para {self.velocidade} km/h.")

    # METODO 3 - BUZINAR
    def buzinar(self):
        print(f"O {self.modelo} está buzinando: BIBI!")

    # METODO PARA EXIBIR AS INFORMACOES
    def __str__(self):
        return (f"Marca: {self.marca} | "
                f"Modelo: {self.modelo} | "
                f"Ano: {self.ano} | "
                f"Cor: {self.cor} | "
                f"Velocidade: {self.velocidade} km/h")

# CRIANDO OS 5 OBJETOS FORA DA CLASSE

carro1 = Carro("Toyota", "Corolla", 2024, "Preto", 80)
carro2 = Carro("Honda", "Civic", 2023, "Branco", 60)
carro3 = Carro("Volkswagen", "Gol", 2020, "Prata", 40)
carro4 = Carro("Chevrolet", "Onix", 2025, "Vermelho", 90)
carro5 = Carro("Hyundai", "HB20", 2022, "Azul", 50)

# LISTA COM TODOS OS OBJETOS (FORA DA CLASSE)

carros = [carro1, carro2, carro3, carro4, carro5]

# EXIBINDO TODOS OS OBJETOS DA LISTA

print("\n===== LISTA DE CARROS CADASTRADOS =====\n")

for carro in carros:
    print(carro)

# TESTANDO OS METODOS

print("\n===== TESTANDO OS METODOS =====\n")

carro1.acelerar(20)
carro2.frear(15)
carro3.buzinar()