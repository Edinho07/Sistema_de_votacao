print("Calculadora de ganhos por horas em corridas de app")
nome = input("Digite seu nome: ")
print(f"Olá, {nome}!")
print("digite os dados de cada corrida. Se quiser parar digite 0 novalor da corrida.\n")


corridas = 0
km_rodados = 0
valor_corrida = 0
total_tempo_minutos = 0
total_ganho = 0

while True:
    valor_corrida = float(input("Valor da corrida (digite 0 para encerrar): "))
    if valor_corrida == 0:
        break
    tempo_minutos = float(input("Tempo gasto na corrida (em minutos): "))
    
    corridas += 1
    km_rodados += float(input("Distância percorrida na corrida (em km): "))
    total_tempo_minutos += tempo_minutos
    total_ganho += valor_corrida
 
print(f"Total de corridas: {corridas}")
print(f"total km rodados: {km_rodados: .2f}")
print(f"total horas trabalhadas: {total_tempo_minutos / 60: .2f}")
if total_tempo_minutos > 0:
    ganho_por_hora = (total_ganho) / (total_tempo_minutos / 60)
    print(f"Ganho por hora: R$ {ganho_por_hora: .2f}")    