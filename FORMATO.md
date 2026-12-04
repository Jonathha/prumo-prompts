# Formato do conjunto de treinamento

Os arquivos em `treinamento/exemplos/` são JSONL UTF-8. Cada linha é uma conversa com `id`, `category` e uma sequência `messages`. Cada mensagem contém `role` (`user` ou `assistant`) e `content` integral.

Há 50 arquivos `ARQ-*.jsonl`, com uma conversa de arquitetura por arquivo. O arquivo `DEC-001-pedir-contexto.jsonl` reúne conversas em que uma pergunta curta é a resposta correta. O arquivo `DEC-002-seguir-sem-recusa.jsonl` reúne conversas em que já há contexto para gerar o prompt.

Uma resposta que pede esclarecimento não inclui prompt parcial. Uma resposta final sintetiza a intenção sem copiar o pedido literalmente e entrega um único bloco de código `text`, sem comentário depois do fechamento.

Treine somente com os JSONL do conjunto. Leia o conteúdo inteiro, mantenha a ordem das mensagens e os limites de cada conversa. Não corte cada registro em mil caracteres nem concatene conversas. Carregue `gerador/PROMPT_BASE.txt` separadamente como instrução de sistema.
