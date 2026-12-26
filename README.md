# Calculadora Financeira

Aplicação desktop em Python para cálculos financeiros do dia a dia, desenvolvida com CustomTkinter.

[![Versão](https://img.shields.io/github/v/release/danielnunes-acess/calculadora?label=vers%C3%A3o)](https://github.com/danielnunes-acess/calculadora/releases/latest)

## Download para Windows

**[Baixar a versão mais recente (.exe)](https://github.com/danielnunes-acess/calculadora/releases/latest/download/Calculadora-Financeira.exe)**

Baixe o arquivo e abra-o no Windows. Não é necessário instalar Python. O Windows pode exibir um aviso por o aplicativo não possuir assinatura digital; nesse caso, confirme que baixou o executável pela página oficial de [releases](https://github.com/danielnunes-acess/calculadora/releases).

Versão atual do código: **1.0.0**.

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

## Publicar uma versão no GitHub

O GitHub Actions cria o executável e publica uma Release automaticamente quando uma tag de versão é enviada:

1. Atualize `APP_VERSION` em `calc3.py` usando o formato `MAJOR.MINOR.PATCH` (por exemplo, `1.0.1`).
2. Faça commit e envie as alterações para a branch `main`.
3. Crie e envie uma tag com o prefixo `v` que corresponda à versão do código (por exemplo, `v1.0.1`).
4. Aguarde a execução de **Actions**. A Release ficará disponível em [Releases](https://github.com/danielnunes-acess/calculadora/releases), com o arquivo `Calculadora-Financeira.exe` para download.

O executável é publicado como anexo da Release; não é necessário adicionar arquivos grandes de `dist/` ao repositório.

## Estrutura do projeto

```text
Calculadora Financeira/
├── .github/
│   └── workflows/
│       └── release.yml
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
