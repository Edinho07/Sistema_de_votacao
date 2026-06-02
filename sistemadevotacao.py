nome = input("Digite seu nome: ")
sobrenome = input("Digite seu sobrenome: ")
print(f"Olá, {nome} {sobrenome}!")

votos_caiado = 0
votos_lula = 0

print("Digite o número 1 para votar em caiado: ")
print("Digite o número 2 para votar em lula: ")
print("Digite o número 0 para encerrar e ver o resultado: ")

while True:
    voto = int(input("Digite seu voto: "))
    if voto == 1:
        print("Voto registrado para Caiado.")
        votos_caiado += 1
        if votos_caiado % 2 == 0:
            votos_lula += 1
            print("regra ativada: 1 voto automatico para lula")
    elif voto == 2:
        print("Voto registrado para Lula.")
        votos_lula += 1
    elif voto == 0: 
        break
    else:
        print("Voto inválido. Tente novamente.")

print(f"Total de votos para Caiado: {votos_caiado}")
print(f"Total de votos para Lula: {votos_lula}")            