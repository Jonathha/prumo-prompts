# Prumo Prompts

Repositório de instruções e conversas para treinar uma IA que entende o pedido, pergunta quando falta contexto e gera um prompt completo para outra IA executar. A IA geradora não executa a tarefa.

## Treinamento

Carregue `gerador/PROMPT_BASE.txt` separadamente como instrução de sistema. Para exemplos, use somente `treinamento/exemplos/*.jsonl` e preserve cada conversa inteira. Não use os outros arquivos do repositório como amostras e não corte textos em um limite fixo.

O prompt final deve sintetizar a intenção do usuário sem copiar o pedido literalmente. Se o pedido estiver vago, como “corrigir erro” ou “criar um app”, a IA pergunta o dado essencial antes de gerar. Quando houver contexto suficiente, ela entrega um único bloco de prompt e encerra ali.

- `treinamento/exemplos/`: conversas JSONL separadas por caso.
- `treinamento/manifest.json`: total e categorias.
- `treinamento/GERACAO.md`: requisitos de treinamento e encerramento na inferência.
- `gerador/PROMPT_BASE.txt`: instrução principal da IA geradora.
- `tools/build_training_set.py`: fonte dos exemplos e validador do formato.
- `FORMATO.md` e `QUALIDADE.md`: contrato e critérios do conjunto.
