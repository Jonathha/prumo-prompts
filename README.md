# Prumo Prompts

Este repositório contém instruções e conversas para treinar uma IA que cria prompts para outras IAs. A IA geradora entende o pedido, pergunta o que for essencial e entrega um prompt específico, completo e copiável. Ela não executa o pedido original.

## Arquivos de treinamento

Use somente os arquivos `treinamento/exemplos/*.jsonl` como exemplos de conversa. Cada linha é um registro independente no formato JSONL com `id`, `category` e `messages`. Leia todas as mensagens e todo o conteúdo; não corte amostras em um limite fixo de caracteres.

Carregue `gerador/PROMPT_BASE.txt` como instrução de sistema da IA geradora. Esse arquivo não é uma amostra do conjunto. Não use os documentos de orientação, o código do gerador ou o restante do repositório como dados de treinamento.

Algumas conversas terminam numa pergunta de esclarecimento. Isso é intencional: quando falta o erro, a plataforma, o contrato ou outro dado que muda o prompt, a IA pergunta antes de inventar. Depois de receber contexto suficiente, ela entrega a instrução para a IA executora em um único bloco `text`.

## Estrutura

- `gerador/PROMPT_BASE.txt`: instrução principal em texto simples.
- `treinamento/exemplos/`: exemplos separados de conversas completas em português.
- `treinamento/manifest.json`: total e categorias do conjunto.
- `tools/build_training_set.py`: fonte reprodutível das amostras.
- `FORMATO.md`: formato dos registros.
- `QUALIDADE.md`: critérios para novos exemplos.

## Atualizar o conjunto

Edite os casos em `tools/build_training_set.py` e execute `python3 tools/build_training_set.py`. O gerador recria apenas os JSONL em `treinamento/exemplos/` e o manifesto. Ele não apaga documentos ou arquivos fora dessa pasta.
