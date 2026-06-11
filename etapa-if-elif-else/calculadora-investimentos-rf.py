# EXERCÍCIO 04 - CALCULADORA DE INVESTIMENTOS DE RENDA FIXA


investimento = {
    "LCI": "3", "LCA": "2", "CDB": "1"
}

calculo_investimento = {
    "CDB": "CDB_Calc",
    "LCA": "LCA_Calc",
    "LCI": "LCI_Calc",
}

taxa_ir = (0.225, 0.200, 0.175, 0.150)
CDI = 0.1465
taxa_efetiva = CDI * 0.90


print("Tipos de investimento disponíveis: \n 1 - CDB\n 2 - LCA \n 3 - LCI")
print("\nLembrando que: \n - CDB cobra imposto de renda e rende 100% do CDI. \n - LCA  e LCI não cobram imposto de renda e tem rendimento de 90% do CDI. \n - CDI hoje está em 14,65% ao ano.")
tipo_escolhido = int(input(f"\nEscolha um tipo de investimento de 1 à 3: "))


if tipo_escolhido == 1:
    print("Você escolheu o tipo de investimento CDB.")
elif tipo_escolhido == 2:
    print("Você escolheu o tipo de investimento LCA.")
elif tipo_escolhido == 3:
    print("Você escolheu o tipo de investimento LCI.")
else:
    print("Escolha um tipo de investimento válido!.")


valor = float(input("\nQual valor você gostaria de resgatar? "))


if tipo_escolhido == 1:
    dias_investidos = int(input("Quantos dias o valor permaneceu investido? "))


def imposto_dias():
    if tipo_escolhido == 1:
        if dias_investidos <= 180:
            return taxa_ir[0]
        elif dias_investidos <= 360:
            return taxa_ir[1]
        elif dias_investidos <= 720:
            return taxa_ir[2]
        else:
            return taxa_ir[3]
imposto_dias()


if tipo_escolhido == 1:
    rendimento_bruto = valor * CDI
    ir = rendimento_bruto * imposto_dias()
    rendimento_liquido = rendimento_bruto - ir
    Valor_CDB: float = (rendimento_liquido + valor)
elif tipo_escolhido == 2:
    rendimento_liquido_LC = valor * (CDI * taxa_efetiva)
    Valor_LCA: float = (rendimento_liquido_LC + valor)
else:
    rendimento_liquido_LC = valor * (CDI * taxa_efetiva)
    Valor_LCI: float = (rendimento_liquido_LC + valor)


if tipo_escolhido == 1:
    print(f"Valor imposto de renda: {ir}.\nValor total: {Valor_CDB:.2f}.")
elif tipo_escolhido == 2:
    print(f"Valor imposto de renda: Isento.\nValor total: {Valor_LCA:.2f}.")
else:
    print(f"Valor imposto de renda: Isento.\nValor total: {Valor_LCI:.2f}.")

