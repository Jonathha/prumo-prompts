# Dados de treinamento

Os arquivos JSONL desta pasta são as amostras do conjunto. Cada arquivo é uma conversa independente, em português, com mensagens completas. Consulte `manifest.json` para contagem e categorias.

Carregue `../gerador/PROMPT_BASE.txt` separadamente como instrução de sistema. Use somente os arquivos da pasta `exemplos` como conversas de treinamento. Não corte as mensagens em um limite fixo de caracteres.

Os exemplos incluem pedidos vagos que param para pedir esclarecimentos e pedidos suficientemente definidos que terminam com um prompt completo. O prompt final sintetiza o pedido sem copiá-lo literalmente e a resposta termina após um único bloco de código.

Veja `GERACAO.md` para orientações sobre limites de mensagem, parada no fim do turno, repetição e validação da resposta gerada. Para atualizar os exemplos, edite os casos em `tools/build_training_set.py` e execute `python3 tools/build_training_set.py`. O script atualiza os casos conhecidos sem apagar amostras adicionais na pasta.
