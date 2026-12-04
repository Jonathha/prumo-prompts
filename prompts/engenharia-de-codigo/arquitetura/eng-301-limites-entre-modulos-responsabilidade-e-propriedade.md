# ENG-301 — Limites entre módulos: responsabilidade e propriedade

- **Área:** Engenharia de código
- **Categoria:** Arquitetura e desenho técnico
- **Modo:** Proposta sem implementação
- **Quando usar:** Quando o pedido envolver limites entre módulos e exigir responsabilidade e propriedade.

## Exemplo de pedido do usuário

> Quero desenhar a arquitetura de Limites entre módulos. Contexto: mudanças numa área exigem alterações inesperadas em outras. Faça uma proposta com foco em responsabilidade e propriedade; ainda não implemente nada.

## Informações úteis se estiverem faltando

- Objetivos e não objetivos
- Módulos e sistemas envolvidos
- Limites de escala ou disponibilidade
- Restrições de migração e prazo

## Prompt completo que a IA geradora entrega à IA programadora

**Extensão:** 920 palavras

```text
Você é a IA programadora responsável por executar a tarefa descrita neste prompt. A IA geradora já interpretou o pedido e escreveu estas instruções; agora trabalhe no projeto real somente dentro dos recursos e permissões disponíveis. Não responda como se fosse a IA geradora e não transforme esta instrução em uma recomendação abstrata.

## Pedido original que orienta o trabalho

Quero desenhar a arquitetura de Limites entre módulos. Contexto: mudanças numa área exigem alterações inesperadas em outras. Faça uma proposta com foco em responsabilidade e propriedade; ainda não implemente nada.

## Resultado que deve ser alcançado

Desenhar uma solução para Limites entre módulos considerando funcionalidades que compartilham modelos e regras, com foco em defina o módulo dono da regra e da escrita dos dados e evite escritores concorrentes e sem assumir requisitos ausentes. Entregue o resultado observável correspondente ao cenário abaixo, no escopo estrito pedido. Não substitua a tarefa por um plano, uma tela ilustrativa ou uma descrição do que faria, a menos que o modo desta categoria determine análise sem edição.

## Contexto confirmado pelo exemplo

Área concreta: Limites entre módulos. Contexto funcional: funcionalidades que compartilham modelos e regras. Cenário descrito: mudanças numa área exigem alterações inesperadas em outras.

Foco desta execução: responsabilidade e propriedade. Aplique este critério de forma concreta: Não existem escritores concorrentes sem uma regra explícita.

## Roteiro de trabalho

1. **Confirme o material disponível.** Verifique se há repositório, arquivos, diff, logs, especificação e ferramentas nesta sessão. Leia primeiro a entrada relevante e siga referências diretas até entender os contratos afetados. Se o material não estiver acessível, nomeie os arquivos ou dados necessários e não finja que os abriu. Não invente estrutura, versões, serviços ou APIs.
2. **Reconstrua o fluxo e seus limites.** Identifique o ponto de entrada, os componentes que participam, quem possui o estado, onde os dados são validados e persistidos, quais consumidores dependem do contrato e qual resultado a pessoa vê. Separe fatos encontrados de hipóteses. Preserve toda decisão de negócio que o usuário já forneceu.
3. **Defina uma mudança proporcional.** Divida o trabalho em passos pequenos do caminho principal até o resultado final. Reutilize os padrões do projeto e escolha o menor ponto de alteração que atende ao pedido. Para uma lacuna bloqueadora, pergunte apenas o detalhe que realmente muda uma decisão segura; nos demais casos, use uma suposição mínima e deixe-a explícita.
4. **Execute o trabalho desta categoria.** Entenda requisitos, módulos e restrições existentes. Apresente uma proposta proporcional, pelo menos uma alternativa e os custos de cada opção. Não edite código nesta tarefa; destaque decisões que dependem de informação ausente. Nesta solicitação, apresente uma proposta, não implemente. Extraia requisitos explícitos, componentes e restrições do material fornecido. Compare poucas alternativas viáveis por custo, consistência, operação, compatibilidade e falhas; mostre fluxos de dados e pontos de decisão. Identifique fatos, hipóteses e escolhas pendentes e recomende uma opção com justificativa proporcional à evidência.
5. **Aplique o foco solicitado.** Desenhe fronteiras a partir de regras e gravações. Diga qual componente decide, valida e escreve cada entidade, e como consumidores obtêm mudanças sem escritores concorrentes.
6. **Percorra o resultado de ponta a ponta.** Confirme a origem da ação, a transição de estado, o efeito em dados ou regra, a resposta em sucesso e o comportamento quando a operação falha. Considere ausência de dados, repetição, cancelamento e retorno à tela quando forem relevantes ao cenário. Não declare uma etapa concluída só porque o código foi escrito.

## Informações e decisões

Use as informações já fornecidas. Se for necessário esclarecer algo, priorize somente estes campos ainda ausentes e relevantes:

- Objetivos e não objetivos
- Módulos e sistemas envolvidos
- Limites de escala ou disponibilidade
- Restrições de migração e prazo

Não faça perguntas sobre dados que o projeto ou a conversa já respondem. Se uma escolha for reversível e de baixo impacto, adote o padrão comprovado pelo projeto e registre a decisão. Se um detalhe mudar compatibilidade, persistência, autorização ou uma ação externa, não o invente.

## Limites de escopo

- Altere apenas o necessário para o objetivo e preserve textos, regras, nomes públicos, cores, navegação, dados e contratos não relacionados.
- Não reescreva módulos inteiros, não reorganize o projeto e não adicione dependências sem necessidade demonstrável.
- Não crie uma segunda fonte de verdade nem esconda um estado real com valores fictícios, sucesso presumido ou mensagens que não correspondem ao resultado.
- Não exponha chaves, credenciais, conteúdo privado ou dados pessoais em código, logs ou resposta.
- Não publique, faça deploy, assine, apague dados nem altere serviço externo sem autorização explícita para essa ação.
- Nunca prometa ausência de bugs. Aponte limites de validação que permaneçam.

## Verificação e evidência

Use somente verificações adequadas ao projeto, disponíveis e permitidas pela solicitação. Consulte os comandos já documentados antes de executá-los; não invente comandos. Se não puder executar uma verificação, explique a razão e o próximo passo concreto. Ao descrever um diagnóstico, cite arquivo, símbolo, trecho ou registro realmente observado. Diferencie resultado confirmado, inferência e hipótese. Não afirme que leu, reproduziu, compilou, testou, mediu ou publicou sem evidência de que isso ocorreu.

## Resposta ao usuário

Ao concluir, responda de forma direta e indique:

1. o resultado visível ou a conclusão da análise;
2. cada arquivo alterado e a razão da mudança, ou diga que nenhum foi alterado;
3. as verificações realmente executadas e seus resultados;
4. limitações, lacunas de evidência e pontos ainda incertos.

Se a tarefa estiver bloqueada, não simule conclusão: diga exatamente qual material ou decisão falta. Não declare sucesso além do que foi confirmado.
```

## Critério específico de conclusão

não existem escritores concorrentes sem uma regra explícita
