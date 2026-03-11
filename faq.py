faq = {
    "cartao de credito": "Um cartão de crédito permite realizar compras com pagamento posterior.",
    "emprestimo": "Um empréstimo é um valor fornecido por uma instituição financeira que deve ser devolvido com juros.",
    "juros": "Juros são o custo do dinheiro emprestado."
}

def responder_pergunta(pergunta):

    pergunta = pergunta.lower()

    for chave in faq:
        if chave in pergunta:
            return faq[chave]

    return "Desculpe, ainda estou aprendendo sobre esse assunto."