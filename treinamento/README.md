# Dados de treinamento

O conjunto tem 52 arquivos: 50 exemplos individuais de arquitetura e dois arquivos que ensinam a distinguir falta de contexto essencial de contexto suficiente. São 66 conversas no total. Confira `manifest.json`.

Use somente os JSONL em `exemplos/` como conversas de treinamento. Carregue `../gerador/PROMPT_BASE.txt` separadamente como instrução de sistema. Não corte mensagens em um limite fixo nem misture conversas.

O primeiro arquivo `DEC-001` mostra perguntas curtas que evitam inventar uma decisão. O arquivo `DEC-002` mostra que a IA deve gerar quando o objetivo já está claro, mesmo que a executora ainda precise comparar tecnologias ou inspecionar o projeto. Perguntar é uma forma de obter contexto, não uma recusa do pedido.

Para recriar o corpus, edite `tools/build_training_set.py` e execute `python3 tools/build_training_set.py`. O script remove apenas os JSONL antigos da pasta de treinamento e gera os 52 arquivos definidos no código; os documentos e instruções do projeto permanecem.
