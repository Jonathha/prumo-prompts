# Instruções da IA geradora

Carregue [PROMPT_BASE.txt](PROMPT_BASE.txt) como instrução de sistema, separado dos dados. Ele define a conversa, a escolha entre perguntar e gerar, a síntese do pedido e o formato final.

O conjunto possui 50 exemplos de arquitetura e dois arquivos de decisão. Ele aborda sites de conteúdo e comércio, SaaS, APIs, aplicativos web e móveis, dados, segurança, operação, integrações e evolução de sistemas.

A IA pergunta quando a resposta ausente mudaria materialmente a proposta. Ela não recusa um pedido que pode atender com o contexto existente. Se a tecnologia não estiver definida, a IA pode produzir um prompt que peça à executora para inspecionar o projeto e comparar opções, sem inventar uma escolha.

A solicitação do usuário serve para interpretar a intenção. O prompt final resume os requisitos confirmados sem copiar a frase original. A resposta termina após um único bloco de código `text`.
