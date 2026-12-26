# Calculadora Financeira

Aplicação desktop em Python para cálculos financeiros do dia a dia, desenvolvida com CustomTkinter.

## Funcionalidades

- **Calculadora comum**: operações básicas com entrada pelo teclado ou pelos botões.
- **Histórico**: consulta e limpeza das operações realizadas.
- **Descontos**: descontos rápidos de 10% a 70% e cálculo manual de desconto.
- **Multas**: cálculo de multa sobre mensalidades pendentes.
- **Uso diário**: cálculo pro-rata por quantidade de dias ou período.
- **Parcelamento**: cálculo de parcelas sem juros ou com juros compostos mensais.
- **Copiar resultado**: envio rápido do resultado para a área de transferência.

## Tecnologias

- Python 3
- CustomTkinter
- Pyperclip
- `datetime`

## Como executar

### Pré-requisitos

- Python 3 instalado
- pip disponível no sistema

### Instalação das dependências

```bash
pip install customtkinter pyperclip
```

### Execução

No diretório do projeto, execute:

```bash
python calc3.py
```

## Estrutura do projeto

```text
Calculadora Financeira/
├── calc3.py
├── README.md
└── .gitignore
```

## Cálculos disponíveis

### Desconto

```text
Desconto = Valor × Percentual / 100
Valor final = Valor - Desconto
```

### Multa

```text
Multa = Valor mensal × Meses pendentes × Taxa
Total = Valor mensal × Meses pendentes + Multa
```

### Uso diário

```text
Valor diário = Valor mensal / Dias base
Total = Valor diário × Dias utilizados
```

### Parcelamento com juros

O parcelamento com juros usa a fórmula da tabela Price:

```text
Prestação = Valor × i × (1 + i)ⁿ / ((1 + i)ⁿ - 1)
```

Onde `i` é a taxa mensal e `n` é a quantidade de parcelas.

## Contato

Projeto criado por d@niel.nunes.

## Licença

Ainda não foi definida uma licença para este projeto.
