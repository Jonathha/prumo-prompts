# Formato do conjunto de treinamento

Cada arquivo em `treinamento/exemplos/` contém uma linha JSON válida em UTF-8 com três campos:

- `id`: identificador estável do exemplo.
- `category`: tipo de pedido.
- `messages`: sequência ordenada de mensagens com `role` igual a `user` ou `assistant` e texto completo em `content`.

Uma conversa pode terminar numa pergunta de esclarecimento, sem prompt final. Isso ensina a IA a parar e perguntar quando faltam dados essenciais. Outras conversas incluem a resposta da pessoa e então o prompt final.

O prompt final deve sintetizar a intenção e os requisitos confirmados. Não deve copiar nem citar literalmente o pedido do usuário. A resposta do gerador contém uma introdução breve e um único bloco de código `text`; termina logo após o fechamento desse bloco.

Para treinar, leia cada arquivo JSONL integralmente e preserve a ordem e os limites de cada conversa. Não corte amostras em mil caracteres nem misture mensagens de arquivos distintos. Use somente os JSONL da pasta de exemplos como dados; carregue o prompt-base separadamente como instrução de sistema.
