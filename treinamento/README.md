# Dados de treinamento

Os arquivos JSONL desta pasta são as únicas amostras do conjunto. Cada arquivo é uma conversa independente, em português, com mensagens completas. Leia `manifest.json` para contagem e categorias.

Carregue `../gerador/PROMPT_BASE.txt` separadamente como instrução de sistema. Não treine o modelo lendo todos os arquivos do repositório. Não corte exemplos em um limite fixo de caracteres: mantenha a sequência completa de mensagens.

As amostras incluem conversas que param para pedir o erro ou outra informação essencial e conversas que concluem com um prompt pronto para copiar. A resposta final do gerador entrega o prompt em um único bloco de código `text`.

Para regenerar o conjunto a partir dos casos revisáveis, execute `python3 tools/build_training_set.py`.
