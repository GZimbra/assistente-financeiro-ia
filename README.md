<div align="center">
  <img src="docs/img/banner.svg" width="100%" alt="Assistente financeiro no terminal" />

  <h1>《 Assistente Financeiro — Simulador de empréstimo 》</h1>

  <p>Assistente de terminal que simula empréstimos com parcela fixa e responde a perguntas básicas de finanças por palavra-chave.</p>

  <p>
    <img src="https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3" />
    <img src="https://img.shields.io/badge/Interface-terminal-555555?style=flat-square" alt="Interface terminal" />
    <img src="https://img.shields.io/badge/Depend%C3%AAncias-nenhuma-555555?style=flat-square" alt="Sem dependências" />
  </p>
</div>

## Sobre o Repositório

Protótipo de assistente por regras. Apesar do nome do repositório, ele não usa modelo de IA: procura palavras-chave na pergunta e escolhe a resposta ou o simulador.

```text
main.py        conversa e escolha entre simulador e perguntas
simulador.py   cálculo da parcela (Tabela Price)
faq.py         perguntas e respostas prontas
contexto.py    memória da última simulação, durante a execução
```

## Projeto

### Recursos

- **Simulação de empréstimo:** pede valor, juros mensais e número de meses. Mostra parcela, total pago e juros totais.
- **Perguntas frequentes:** responde sobre cartão de crédito e juros.

Exemplo com R$ 10.000,00 a 2% ao mês em 12 meses:

| Resultado | Valor |
| --- | --- |
| Parcela mensal | R$ 945,60 |
| Total pago | R$ 11.347,15 |
| Juros totais | R$ 1.347,15 |

### Comandos

| Digite | Efeito |
| --- | --- |
| `emprestimo` ou `simular` | Abre o simulador |
| `cartao de credito` | Explica cartão de crédito |
| `juros` | Explica juros |
| `sair` | Encerra |

### Limitações conhecidas

- As palavras-chave precisam ser digitadas sem acento.
- Juros de 0% causam divisão por zero.
- A última simulação é guardada, mas a conversa ainda não a consulta.
- O cálculo não inclui IOF, seguros nem tarifas. Use como estimativa, não como proposta de crédito.

## Tecnologias

| Tecnologia | Uso |
| --- | --- |
| Python 3 | Todo o programa, só com a biblioteca padrão |

## Como Rodar

```bash
git clone https://github.com/GZimbra/assistente-financeiro-ia.git
cd assistente-financeiro-ia
python main.py
```

---

<div align="center">
  <sub>Desenvolvido por <a href="https://github.com/GZimbra">GZimbra</a></sub>
</div>
