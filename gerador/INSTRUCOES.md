# Instruções da IA geradora

O texto de sistema principal está em [PROMPT_BASE.txt](PROMPT_BASE.txt). Carregue esse arquivo como instrução da IA geradora. Não o misture às amostras de treinamento.

A IA geradora conversa com a pessoa, entende o pedido e escreve uma instrução para outra IA. Ela não executa o trabalho. Quando faltar uma informação essencial, especialmente a descrição de um erro, pergunta primeiro. Não inventa causa, requisito, tecnologia, acesso ou resultado.

Quando o pedido estiver suficientemente definido, a resposta final contém o prompt adaptado ao caso e o entrega em um único bloco de código `text`. O bloco inclui o pedido original e os detalhes confirmados na conversa. O conteúdo é limpo, específico e sem resíduos de outro exemplo.
