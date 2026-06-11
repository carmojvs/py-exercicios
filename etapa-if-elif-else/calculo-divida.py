# EXERCÍCIO 03 - CÁLCULO DE DÍVIDA

def tabela_de_divida():
    tabela_divida = [
        {"parcelas": q, "juros": 10 + ((i) * 5)}
        for i, q in enumerate(range(3, 13, 3))
    ]
    valor_divida = int(input("Qual o valor da sua dívida? "))
    print(f"\nO valor final em 1x parcela de sua dívida é R$ {valor_divida} reais.\n")

    for item in tabela_divida:
        total = valor_divida * (1 + item['juros'] / 100)
        valor_parcela = total / item['parcelas']
        valor_juros_reais = total - valor_divida
        print(f"Total: R$ {total:.2f} | Total de juros: R$ {valor_juros_reais:.2f} | Preço final parcelado em {item['parcelas']}x de R$ {valor_parcela:.2f}.\n")
tabela_de_divida()

