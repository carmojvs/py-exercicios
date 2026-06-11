# EXERCÍCIO 02 - TABELA SIMULADOR DE PREÇO DE VEÍCULOS



def tabela_de_valores():
    while True:
        tabela = [{"parcela": quantidade, "acrecimo": (quantidade / 6) * 3.0} for quantidade in range(6, 61, 6)]


        valor_carro =int(input("Qual o valor do carro? "))
        valor_desconto = valor_carro * 0.80

        print(f"\nO preço final do carro à vista com 20% de desconto: {valor_desconto} reais.")
        print("\nValores parcelados, com acrécimo:")

        for item in tabela:
            total = valor_carro * (1 + item['acrecimo'] / 100)
            valor_parcela = total / item['parcela']

            print(f"Preço final parcelado em {item['parcela']}x de R$ {valor_parcela:.2f} (Total: R$ {total:.2f})")

        print("\n")
tabela_de_valores()
