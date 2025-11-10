# -------------------------------------------
# Projeto: Orçamento de Aluguel - Imobiliária R.M
# Versão simplificada
# -------------------------------------------

import csv

def calcular_aluguel(tipo, quartos, vagas, tem_criancas):
    if tipo == "apartamento":
        aluguel = 700
        if quartos == 2:
            aluguel += 200
        if vagas > 0:
            aluguel += 300
        if not tem_criancas:
            aluguel *= 0.95
    elif tipo == "casa":
        aluguel = 900
        if quartos == 2:
            aluguel += 250
        if vagas > 0:
            aluguel += 300
    elif tipo == "estudio":
        aluguel = 1200
        if vagas >= 2:
            aluguel += 250
            if vagas > 2:
                aluguel += (vagas - 2) * 60
    else:
        raise ValueError("Tipo de imóvel inválido!")
    return round(aluguel, 2)


def gerar_csv(aluguel, parcelas_contrato, nome_arquivo):
    valor_contrato = 2000
    parcelas = min(parcelas_contrato, 5)
    valor_parcela = round(valor_contrato / parcelas, 2)

    with open(nome_arquivo, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Mês", "Aluguel", "Parcela do contrato", "Total do mês"])
        for mes in range(1, 13):
            contrato_mes = valor_parcela if mes <= parcelas else 0
            total_mes = aluguel + contrato_mes
            writer.writerow([mes, f"{aluguel:.2f}", f"{contrato_mes:.2f}", f"{total_mes:.2f}"])

    print(f"Arquivo '{nome_arquivo}' criado com sucesso!")


def main():
    print("=== GERADOR DE ORÇAMENTO R.M ===")
    tipo = input("Tipo de imóvel (apartamento / casa / estudio): ").strip().lower()
    quartos = int(input("Quantos quartos (1 ou 2): ").strip())
    vagas = int(input("Quantas vagas de garagem (0 se não): ").strip())
    criancas = input("Tem crianças? (s/n): ").strip().lower()
    tem_criancas = criancas == "s"
    parcelas_contrato = int(input("Parcelas do contrato (1 a 5): ").strip())

    aluguel = calcular_aluguel(tipo, quartos, vagas, tem_criancas)
    print(f"Valor do aluguel mensal: R$ {aluguel:.2f}")
    gerar_csv(aluguel, parcelas_contrato, "orcamento_12_meses.csv")
    print("Orçamento gerado com sucesso!")


if __name__ == "__main__":
    main()
