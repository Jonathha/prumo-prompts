# Prumo Prompts

Biblioteca organizada de exemplos completos para uma IA que **cria prompts sob medida**. A IA geradora interpreta o pedido e monta uma instrução longa o bastante para orientar o trabalho real, adaptando objetivo, contexto, fluxo, limites e resultado à solicitação concreta. Os exemplos são referências para compor, não respostas para copiar sem entender.

> O conteúdo inicial cobre Engenharia de código: 500 prompts individuais, em português, com exemplo de pedido e prompt correspondente. O repositório é uma biblioteca de referência; ele não treina um modelo automaticamente.

## Índice

| Área | Quantidade | Tipo de tarefa |
|---|---:|---|
| [Criação de apps e funcionalidades](prompts/engenharia-de-codigo/implementacao/README.md) | 50 | Implementação |
| [Depuração e correção de bugs](prompts/engenharia-de-codigo/depuracao/README.md) | 50 | Investigação e correção |
| [Revisão de código](prompts/engenharia-de-codigo/revisao/README.md) | 50 | Revisão sem edição |
| [Refatoração e manutenção](prompts/engenharia-de-codigo/refatoracao/README.md) | 50 | Refatoração com comportamento preservado |
| [Testes e garantia de qualidade](prompts/engenharia-de-codigo/testes/README.md) | 50 | Testes no escopo solicitado |
| [Desempenho e uso de recursos](prompts/engenharia-de-codigo/desempenho/README.md) | 50 | Investigação de desempenho |
| [Arquitetura e desenho técnico](prompts/engenharia-de-codigo/arquitetura/README.md) | 50 | Proposta sem implementação |
| [Segurança e privacidade](prompts/engenharia-de-codigo/seguranca/README.md) | 50 | Revisão defensiva |
| [APIs, bancos de dados e integrações](prompts/engenharia-de-codigo/apis-e-dados/README.md) | 50 | Implementação ou análise de integração |
| [Build, CI, documentação e entrega](prompts/engenharia-de-codigo/build-e-entrega/README.md) | 50 | Manutenção de ferramentas e entrega |

## Como usar

1. Leia [as instruções da IA geradora](gerador/INSTRUCOES.md).
2. Identifique o que a pessoa quer que a IA executora faça, o resultado observável e os limites informados.
3. Consulte exemplos próximos na tabela da área. Combine apenas as partes pertinentes e reescreva tudo para o pedido atual.
4. Entregue um prompt copiável, completo e específico; a IA geradora não executa a tarefa nem afirma ter usado ferramentas.

## Regras da coleção

- Cada prompt tem ID estável, categoria, caso de uso, exemplo e critério específico de conclusão.
- Cada arquivo contém um prompt detalhado com contexto, fluxo de trabalho, limites, critérios e formato de resposta; criação de apps orienta a IA a produzir um produto funcional, não apenas uma descrição ou tela estática.
- A extensão serve à utilidade: não repita regras para inflar o texto e não reduza uma tarefa complexa a uma ordem vaga.
- Prompts de revisão e arquitetura deixam explícito quando não devem editar código.
- Nenhum exemplo autoriza inventar acesso ao repositório, comandos executados, evidências ou resultados.
- Uma solicitação ambígua não vira uma ordem ampla: a IA geradora pede apenas a informação essencial ou registra uma suposição segura.
- Veja [a rubrica de qualidade](QUALIDADE.md), [o formato](FORMATO.md), [exemplos completos](EXEMPLOS.md) e [como contribuir](CONTRIBUTING.md).

## Escopo atual

A coleção começa por Engenharia de código. Novas áreas podem ser adicionadas com o mesmo formato, índice e revisão de qualidade. A licença de reutilização ainda precisa ser escolhida pelo proprietário; veja [LICENCA.md](LICENCA.md).
