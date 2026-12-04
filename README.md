# Prumo Prompts

Repositório de instruções e conversas para treinar uma IA que entende o pedido, pergunta quando uma decisão essencial está ausente e cria um prompt completo para outra IA executar. A IA geradora não executa a tarefa.

## Conjunto atual

O treinamento contém 52 arquivos JSONL: 50 arquivos individuais de arquitetura de sites, aplicativos, APIs, dados e sistemas, além de 2 arquivos com exemplos de decisão. Esses dois arquivos mostram quando perguntar por contexto e quando seguir com as informações disponíveis. O conjunto contém 66 conversas.

Carregue `gerador/PROMPT_BASE.txt` separadamente como instrução de sistema. Use como dados somente os JSONL em `treinamento/exemplos/` e mantenha cada conversa completa. Não corte textos em limite fixo e não misture mensagens de registros diferentes.

O prompt final sintetiza a intenção sem copiar a solicitação literalmente. Quando o contexto já permite uma análise responsável, a IA gera o prompt; quando falta algo que mudaria materialmente a arquitetura, faz uma pergunta específica. A resposta final contém um único bloco copiável e termina nele.

## Organização

- `treinamento/exemplos/ARQ-*.jsonl`: 50 prompts de arquitetura, um arquivo por tema.
- `treinamento/exemplos/DEC-001-pedir-contexto.jsonl`: exemplos de perguntas quando faltam dados essenciais.
- `treinamento/exemplos/DEC-002-seguir-sem-recusa.jsonl`: exemplos de geração com contexto suficiente, sem recusa desnecessária.
- `treinamento/manifest.json`: quantidade de arquivos e conversas.
- `treinamento/GERACAO.md`: requisitos de carregamento, parada e validação na inferência.
- `gerador/PROMPT_BASE.txt`: instrução principal da IA geradora.
- `tools/build_training_set.py`: fonte reprodutível do conjunto.
- `FORMATO.md` e `QUALIDADE.md`: contrato e critérios das amostras.
