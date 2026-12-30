# Document Checker

## Objetivo

O **Document Checker** verifica o estado de uma lista de arquivos de documentos e gera um relatorio resumido com a quantidade de documentos em cada estado. O projeto utiliza `pathlib` para localizar e ler os arquivos de forma segura.

## Requisitos

- Python 3 instalado.
- Sistema operacional compatível com Python e com acesso ao sistema de arquivos.

Nao sao necessarias bibliotecas externas.

## Estrutura das pastas

```text
file-handling/
|-- documents/
|   |-- handbook.txt
|   |-- policy.txt
|   |-- report.txt
|   `-- subfolder/
`-- month-01-python-essentials/
    |-- README.md
    |-- document_checker.py
    |-- documents/
    `-- logs/
        `-- example_output.txt
```

- `documents/` na raiz do projeto contem os documentos analisados pelo programa.
- `month-01-python-essentials/document_checker.py` contem o codigo principal.
- `month-01-python-essentials/logs/example_output.txt` guarda um exemplo da saida produzida.
- `month-01-python-essentials/documents/` contem arquivos adicionais usados no exercicio.

## Como executar

A partir da raiz do repositorio, execute:

```bash
python3 month-01-python-essentials/document_checker.py
```

O programa procura os documentos em `documents/` na raiz do projeto e mostra cada arquivo com seu estado, seguido de um resumo com a quantidade de documentos em cada categoria.

Exemplo de execucao:

```text
========== DOCUMENT REPORT ==========
policy.txt is valid
handbook.txt is empty
report.txt is unreadable
subfolder is invalid
========== SUMMARY ==========
Total documents: 4
valid documents: 1
empty documents: 1
missing documents: 0
unreadable documents: 1
invalid documents: 1
```

## Estados possiveis

- `valid`: o caminho existe e o arquivo pode ser lido em UTF-8; o conteudo nao esta vazio.
- `empty`: o arquivo pode ser lido, mas o conteudo esta vazio ou contem apenas espacos em branco.
- `missing`: o arquivo ou caminho esperado nao existe.
- `unreadable`: o arquivo nao pode ser lido por falta de permissao ou por conter dados que nao podem ser decodificados como UTF-8.
- `invalid`: o caminho esperado existe, mas nao representa um arquivo valido, como uma pasta ou outro tipo de entrada incompatível.