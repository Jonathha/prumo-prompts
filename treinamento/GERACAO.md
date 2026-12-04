# Treinamento e encerramento da resposta

Esta orientação complementa os exemplos. A parada exata da geração depende do modelo e do código de inferência usado no Colab. Os exemplos sozinhos não configuram esse runtime.

## Preparação dos dados

1. Carregue somente `treinamento/exemplos/*.jsonl` como conversas. Leia todos os caracteres de cada mensagem; um limite de mil caracteres pode ser usado apenas para uma prévia visual, nunca para truncar os dados de treino.
2. Preserve cada arquivo como uma conversa separada e mantenha as mensagens `user` e `assistant` na ordem original. Não concatene amostras sem os limites de conversa.
3. Aplique o chat template oficial do tokenizer do modelo. Cada resposta do assistente precisa receber o marcador correto de fim de turno do modelo. Não substitua esse marcador por texto literal inventado.
4. Carregue `gerador/PROMPT_BASE.txt` como instrução de sistema, separada das amostras.

## Geração no Colab ou no aplicativo

1. Configure a geração para parar no token de fim de turno ou EOS correto do modelo carregado. O token e a forma de configurá-lo dependem do tokenizer e do runtime; confirme isso na configuração real antes de alterar código.
2. Não use três crases como único token de parada: há uma crase de abertura e outra de fechamento no mesmo resultado. Depois de reconhecer um bloco `text` completo, um pós-processador pode conservar a resposta até a segunda cerca e descartar qualquer conteúdo posterior.
3. Defina um limite de saída que comporte o tamanho de prompt pedido. Se a saída acabar sem fechar o bloco, marque como incompleta e peça nova geração com limite adequado; não complete conteúdo por adivinhação.
4. Se o modelo repetir frases ou nomes de arquivo, interrompa a saída repetitiva e gere novamente com a configuração apropriada ao modelo. Ajustes como penalidade de repetição dependem do modelo e não devem ser copiados sem validação.
5. Antes de mostrar o resultado, confirme que existe exatamente um bloco `text`, que ele está fechado, que não há comentário depois, que o idioma é o da conversa e que não há trechos duplicados ou palavras soltas de outro assunto.

## Limite conhecido

Este repositório não contém o notebook do Colab nem o código que executa a inferência. Portanto, as regras acima registram o que o pipeline precisa respeitar, mas não afirmam que o Colab foi alterado ou que o fim de turno já está configurado.
