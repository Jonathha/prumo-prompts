# Prumo Prompts

Biblioteca organizada de exemplos para uma IA que **cria prompts sob medida**. A IA geradora interpreta o pedido, consulta padrões desta coleção e entrega uma instrução clara para a IA que vai executar a tarefa.

> O conteúdo inicial cobre Engenharia de código: 500 prompts individuais, em português, com exemplo de pedido e prompt correspondente. O repositório é uma biblioteca de referência; ele não treina um modelo automaticamente.

## Índice

| Área | Quantidade | Tipo de tarefa |
|---|---:|---|
| [Implementação de funcionalidades](prompts/engenharia-de-codigo/implementacao/README.md) | 50 | Implementação |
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
2. Consulte a tabela da área e escolha exemplos próximos do pedido.
3. A IA geradora adapta objetivo, contexto, ferramentas disponíveis, limites e resultado esperado.
4. Entregue o prompt resultante à IA programadora. A IA geradora não afirma que executou a tarefa.

## Regras da coleção

- Cada prompt tem ID estável, categoria, caso de uso, exemplo e critério específico de conclusão.
- Prompts de revisão e arquitetura deixam explícito quando não devem editar código.
- Nenhum exemplo autoriza inventar acesso ao repositório, comandos executados, evidências ou resultados.
- Uma solicitação ambígua não vira uma ordem ampla: a IA geradora pede apenas a informação essencial ou registra uma suposição segura.
- Veja [a rubrica de qualidade](QUALIDADE.md), [o formato](FORMATO.md), [exemplos completos](EXEMPLOS.md) e [como contribuir](CONTRIBUTING.md).

## Escopo atual

A coleção começa por Engenharia de código. Novas áreas podem ser adicionadas com o mesmo formato, índice e revisão de qualidade. A licença de reutilização ainda precisa ser escolhida pelo proprietário; veja [LICENCA.md](LICENCA.md).
