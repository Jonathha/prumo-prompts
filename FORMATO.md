# Formato do conjunto de treinamento

Cada arquivo em `treinamento/exemplos/` contém uma linha JSON válida, codificada em UTF-8, com três campos:

- `id`: identificador estável do exemplo.
- `category`: tipo de pedido.
- `messages`: sequência ordenada de mensagens com `role` igual a `user` ou `assistant` e texto completo em `content`.

Uma amostra pode terminar com uma pergunta de esclarecimento, sem prompt final. Outras contêm a conversa de esclarecimento seguida da resposta final da IA geradora. A resposta final deve trazer o pedido original dentro do prompt e colocar o prompt completo em um único bloco de código `text`.

Para treinar, leia cada arquivo JSONL integralmente e preserve a ordem das mensagens. Não corte o texto em mil caracteres nem combine mensagens de arquivos diferentes. Use somente os JSONL da pasta de exemplos como dados; o prompt-base é carregado separadamente como instrução de sistema.
