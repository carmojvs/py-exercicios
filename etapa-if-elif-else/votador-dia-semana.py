# EXERCÍCIO 01 - VOTADOR

votos = {
    "A": 0, "B": 0, "C": 0, "D": 0, "E": 0
    }

dia_semana = {
"A": "Segunda-feira",
"B": "Terça-feira",
"C": "Quarta-feira",
"D": "Quinta-feira",
"E": "Sexta-feira"
}

quantidade = int(input(f"Informe o número de colaboradores: "))


def pergunta():
    while True:
        print("Informe abaixo o dia da sua preferência de A à E.")

        for letra, dia in dia_semana.items():
            print(f"{letra} - {dia}")
        dia_escolhido: str = input("\nDia escolhido: ").upper()

        if dia_escolhido in votos:
            votos[dia_escolhido] += 1

        if dia_escolhido in dia_semana:
            print(f"Obrigado! Você votou pela live na {dia_semana[dia_escolhido]}.")
            print(f"Votos computados: {i+1}.\n")
            break
        else:
            print("Tente novamente, voto não computado.\n")

for i in range(quantidade):
    pergunta()

maximo_de_votos = max(votos.values())
dia_escolhido = [dia_semana[x] for x, y in votos.items() if y == maximo_de_votos]
print("Resultado: ")

for letra, x in votos.items():
    print(f"{dia_semana[letra]}: {x} voto(s)")

if len(dia_escolhido) > 1:
    print(f"Houve empate entre: {' e '.join(dia_escolhido)} (com {maximo_de_votos} votos), favor realizar uma nova votação.")
else:
    print(f"\nDia mais votado: {dia_escolhido[0]}, com {maximo_de_votos} votos.")

