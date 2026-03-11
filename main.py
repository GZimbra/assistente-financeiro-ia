from simulador import calcular_emprestimo
from faq import responder_pergunta
from contexto import Contexto

contexto = Contexto()

print("Assistente Financeiro Inteligente")
print("Digite 'sair' para encerrar\n")

while True:
    pergunta = input("Você: ")

    if pergunta.lower() == "sair":
        break

    if "emprestimo" in pergunta.lower() or "simular" in pergunta.lower():
        valor = float(input("Valor do empréstimo: "))
        taxa = float(input("Taxa de juros mensal (%): "))
        meses = int(input("Número de meses: "))

        resultado = calcular_emprestimo(valor, taxa, meses)

        contexto.salvar("ultima_simulacao", resultado)

        print("\nResultado da simulação:")
        print(resultado)

    else:
        resposta = responder_pergunta(pergunta)
        print("\nAssistente:", resposta)