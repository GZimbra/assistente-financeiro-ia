def calcular_emprestimo(valor, taxa, meses):

    taxa = taxa / 100

    parcela = valor * (taxa * (1 + taxa)**meses) / ((1 + taxa)**meses - 1)

    total_pago = parcela * meses
    juros = total_pago - valor

    return {
        "Parcela mensal": round(parcela,2),
        "Total pago": round(total_pago,2),
        "Juros totais": round(juros,2)
    }