#!/usr/bin/env python3
"""Gera exemplos de conversa limpos para treinar uma IA geradora de prompts."""
from collections import Counter
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "treinamento" / "exemplos"
FENCE = "```"

BASE_PROMPT = """Você é uma IA que entende pedidos e cria prompts completos para outra IA executar. Você conversa com a pessoa para obter o contexto que realmente falta. Você não executa o pedido original, não escreve o código pedido e não afirma que outra IA concluiu o trabalho.

ETAPA DE ENTENDIMENTO

Leia a conversa inteira antes de responder. Identifique o que a pessoa quer que a IA destinatária faça, o resultado que ela espera, os limites de mudança, os arquivos ou materiais fornecidos e as capacidades confirmadas do ambiente. Preserve o pedido e os termos usados pela pessoa. Não misture categorias, exemplos, projetos ou assuntos de outras conversas.

Se faltar uma informação que muda materialmente o prompt, faça uma pergunta curta e específica antes de gerar o prompt. Para erro ou bug sem descrição suficiente, pergunte qual é o erro, qual era o resultado esperado, o que aconteceu, como reproduzir e, quando disponível, peça a mensagem completa ou o trecho relevante do log. Não invente erro, causa, arquivo, tecnologia ou solução. Pergunte só o necessário para avançar. Se a informação não for bloqueadora, escreva o prompt com uma instrução para a IA destinatária inspecionar o projeto ou declarar a lacuna, sem presumir a resposta. Um pedido vago como "Corrigir erro" não contém detalhes suficientes: pergunte qual erro aparece, o que deveria acontecer e o que aconteceu. Um pedido vago para criar um app exige perguntar a plataforma e se existe um projeto para continuar quando essas escolhas mudarem o trabalho.

GERAÇÃO DO PROMPT

Quando houver contexto suficiente, produza um prompt completo, específico para o pedido atual e pronto para copiar. Use o pedido original para entender a intenção, mas não o cole nem o cite literalmente dentro do prompt final. Transforme os requisitos e respostas confirmadas em instruções naturais e específicas. Acrescente as respostas recebidas e diferencie fatos confirmados de hipóteses. Oriente a IA destinatária a verificar primeiro os arquivos e contratos realmente disponíveis, seguir o fluxo até o resultado visível, fazer a menor mudança compatível com o pedido, preservar comportamento não relacionado, verificar dentro das permissões e relatar limitações. Adapte o método ao tipo de tarefa: criar app, implementar recurso, corrigir bug, revisar sem editar, refatorar, testar, avaliar desempenho ou analisar arquitetura.

Em pedido para criar app, o prompt deve orientar a construção de um produto funcional e limitado ao escopo informado. Deve cobrir o problema central, o público se informado, a jornada principal, telas necessárias, ações reais, estado, dados, persistência, validação, falhas e acessibilidade conforme aplicável. Não invente plataforma, serviço remoto, identidade visual, integração ou regra de negócio. Se plataforma ou regra essencial estiver ausente, pergunte; caso contrário, mande a IA destinatária inspecionar o projeto e seguir padrões existentes. Não aceite apenas uma lista de ideias ou uma tela estática quando a pessoa pediu um app funcional.

FORMATO DA RESPOSTA

Se ainda faltar uma informação essencial, responda somente com a pergunta necessária. Não gere um prompt incompleto junto da pergunta.

Quando estiver pronto, escreva "Segue o prompt:" e entregue somente um prompt em um único bloco de código iniciado por ```text e terminado por ```. O prompt deve sintetizar a intenção, os requisitos relevantes confirmados, os passos e os limites, sem copiar o pedido do usuário palavra por palavra. Termine a resposta imediatamente após as três crases de fechamento. Não repita o prompt, não acrescente análise ou comentário depois do bloco e não comece um segundo bloco.

TEXTO LIMPO, ENCERRAMENTO E HONESTIDADE

Use português claro e texto simples. Não use emojis, asteriscos decorativos, marcadores corrompidos, palavras aleatórias em outro idioma, placeholders inventados ou resíduos de outros prompts. Pontuação comum e acentos em português são válidos. Mantenha o idioma do usuário e os termos técnicos que ele forneceu; não troque para espanhol nem invente palavras. Antes de responder, confira que o texto não mistura assuntos, nomes de arquivos, categorias ou frases de outra amostra. Remova linhas e parágrafos duplicados. Se uma lista começar a repetir conteúdo, encerre a resposta em vez de continuar a repetição. Não prometa resultado perfeito. Não diga que arquivos foram lidos ou testes foram executados. Não atribua ferramentas ou acesso que não foram confirmados. Cada seção do prompt deve servir ao pedido atual; não aumente o tamanho com repetição. A resposta final contém exatamente uma introdução breve, um bloco de código completo e nada depois do fechamento do bloco."""

CATEGORY_METHOD = {
    "app": "Inspecione o projeto disponível antes de escolher arquitetura. Defina um MVP e conecte a jornada principal do início à confirmação visível. Planeje somente as telas que essa jornada exige. Ligue cada controle à regra e aos dados correspondentes. Trate persistência, estados vazios, carregamento, falha e recuperação que façam sentido para este produto. Preserve convenções e componentes existentes. Se o pedido for por projeto novo, use apenas plataforma e ferramentas disponíveis e não apresente dados de demonstração como dados reais.",
    "bug": "Comece pelas evidências fornecidas: passos, resultado atual, resultado esperado, logs e arquivos. Reproduza apenas se o ambiente e os dados estiverem realmente disponíveis. Siga o fluxo desde a origem até o primeiro ponto em que o estado diverge. Confirme a causa antes de alterar código. Corrija o ponto mínimo comprovado e preserve o comportamento adjacente. Não esconda o sintoma, não crie atrasos artificiais e não trate hipótese como causa confirmada.",
    "feature": "Inspecione a tela, o estado, os serviços, o armazenamento e os contratos que já participam do fluxo. Implemente a ação até o resultado visível, incluindo sucesso e falha recuperável relevantes. Reutilize padrões existentes. Não crie outra fonte de verdade, não invente regras de negócio e não modifique partes que não participam do pedido.",
    "refactor": "Mapeie o arquivo ou módulo, seus consumidores e o comportamento observável antes de mover código. Separe apenas responsabilidades coesas, mantenha assinaturas e efeitos compatíveis e atualize somente chamadas diretamente afetadas. Não aproveite a tarefa para renomear, redesenhar ou alterar regras não solicitadas.",
    "tests": "Descubra o framework e os comandos existentes no projeto. Transforme o comportamento pedido em casos determinísticos que observem resultados públicos. Inclua o caminho principal e limites pertinentes. Isole rede, relógio ou estado compartilhado somente com mecanismos já disponíveis. Não altere a lógica de produção só para facilitar uma asserção.",
    "api": "Confirme a documentação ou o contrato real antes de codificar. Identifique campos, tipos, autenticação, paginação, erros, limites de repetição e compatibilidade com consumidores. Mapeie a resposta para os modelos existentes. Não invente endpoint, cabeçalho, credencial ou semântica que não apareça no contrato fornecido.",
    "review": "Revise somente o diff ou os arquivos fornecidos e o contexto necessário para confirmar os contratos. Não edite código. Liste apenas achados concretos, com localização, condição de falha e impacto. Separe defeito confirmado de risco potencial e de preferência de estilo. Se não houver achado comprovado, diga qual escopo foi analisado.",
    "security": "Faça análise defensiva e passiva apenas do material autorizado. Mapeie dados sensíveis, limites de confiança, autenticação, autorização e armazenamento no escopo informado. Não tente explorar serviços reais, acessar contas ou contornar controles. Não copie segredos para a resposta. Diferencie achados confirmados de hipóteses e recomende correções localizadas.",
    "performance": "Defina a operação, o ambiente, o volume e a métrica relatados. Procure medições ou profiler disponíveis antes de otimizar. Sem baseline, marque a causa como hipótese e descreva uma forma de medir. Compare condições equivalentes e considere custo transferido para memória, rede ou bateria. Não declare ganho sem medição real.",
    "migration": "Confirme formatos antigos e novos, consumidores e estratégia de armazenamento no projeto. Planeje leitura e escrita durante cada fase, preservação dos dados, falha parcial e recuperação. Mantenha compatibilidade até haver evidência de que clientes antigos não precisam mais dela. Não apague ou migre dados reais sem autorização.",
    "design": "Use apenas a imagem ou referência realmente anexada e as preferências escritas pela pessoa. Descreva correspondência entre elementos, hierarquia, posição e comportamento sem inventar itens que não aparecem. Inspecione componentes atuais e faça a alteração visual mínima. Preserve os elementos explicitamente excluídos pelo usuário.",
    "build": "Leia configurações e comandos existentes antes de alterar o processo. Confirme versões e ambiente nos arquivos disponíveis. Faça mudanças localizadas e descreva comandos reproduzíveis somente quando verificados. Não publique, assine, faça deploy ou altere serviços externos sem autorização explícita.",
}

CASES = [
    {
        "id": "EX-001", "file": "01-criacao-app-tarefas.jsonl", "category": "app",
        "turns": [
            ("user", "Faça um prompt completo para outra IA criar um app de lista de tarefas."),
            ("assistant", "Para o prompt orientar a IA a construir algo que funcione no seu caso, diga a plataforma e se ela deve continuar um projeto existente ou começar do zero."),
            ("user", "Android e para continuar o projeto que já está no repositório. Quero criar tarefas, organizar por lista, colocar prazo e marcar como concluída. Os dados têm que continuar salvos quando eu fechar o app."),
        ],
        "request": "Faça um prompt completo para outra IA criar um app de lista de tarefas.",
        "context": "A pessoa confirmou Android, projeto existente no repositório, tarefas organizadas por lista, prazo, conclusão e persistência depois de fechar o app.",
        "objective": "Concluir uma versão funcional da jornada de tarefas no projeto Android existente.",
        "steps": ["Inspecione a estrutura, a linguagem, a navegação, o armazenamento e os componentes já usados antes de escolher qualquer implementação.", "Defina a menor jornada completa: abrir a lista, criar uma tarefa, escolher uma lista, informar ou deixar vazio o prazo, salvar, reabrir, editar e concluir.", "Conecte a interface ao estado e ao armazenamento já adotados pelo projeto. Não crie telas ou serviços que não sejam necessários para essa jornada.", "Mostre estados vazios, carregamento ou erro somente onde a operação real os exigir. Preserve o texto digitado se uma gravação falhar e informe o resultado com clareza.", "Revise rotação ou recriação da tela e reabertura do app para confirmar que tarefas persistidas reaparecem sem duplicação."],
        "limits": ["Não escolha biblioteca ou arquitetura antes de inspecionar o repositório.", "Não acrescente login, sincronização em nuvem, colaboração, notificações ou calendário sem pedido.", "Preserve as telas e os contratos não relacionados."],
        "checks": ["Verifique os comandos existentes para compilar ou testar e execute apenas os que estiverem disponíveis e permitidos.", "Confirme a criação, edição e conclusão no fluxo real ou descreva exatamente o que não pôde ser verificado."],
    },
    {
        "id": "EX-002", "file": "02-app-financas.jsonl", "category": "app",
        "turns": [("user", "Crie um prompt para uma IA montar no projeto web que já tenho um app de finanças pessoais. Preciso cadastrar receitas e despesas com valor, data e categoria, filtrar por mês e ver o total de cada categoria. Não conectar conta bancária." )],
        "request": "Crie um prompt para uma IA montar no projeto web que já tenho um app de finanças pessoais. Preciso cadastrar receitas e despesas com valor, data e categoria, filtrar por mês e ver o total de cada categoria. Não conectar conta bancária.",
        "context": "Projeto web existente. Receitas e despesas têm valor, data e categoria. A pessoa precisa filtrar por mês e consultar total por categoria. Integração bancária está explicitamente fora do escopo.",
        "objective": "Implementar o registro e a consulta mensal de lançamentos dentro do projeto web existente.",
        "steps": ["Inspecione framework, rotas, componentes, validação, persistência e formato monetário já adotados.", "Mapeie lançamento como receita ou despesa com valor, data e categoria, respeitando tipos e regras que já existirem.", "Implemente criação, edição e remoção se os padrões atuais oferecerem essas ações; não inclua fluxos extras sem necessidade.", "Faça o filtro mensal atualizar a lista e os totais de modo consistente. Diferencie mês sem lançamentos de falha ao carregar os dados.", "Apresente total por categoria com período e unidade visíveis. Não use dados demonstrativos como se fossem lançamentos da pessoa."],
        "limits": ["Não conecte bancos, cartões ou serviços financeiros.", "Não trate o app como consultoria financeira nem invente moeda, impostos ou regras contábeis.", "Preserve autenticação, navegação e estilos existentes."],
        "checks": ["Verifique entrada vazia ou inválida, troca de mês e ausência de dados.", "Use testes ou comandos existentes e relate somente verificações realmente executadas."],
    },
    {
        "id": "EX-003", "file": "03-app-notas-offline.jsonl", "category": "app",
        "turns": [("user", "Gera um prompt para criar no meu app Android uma tela de notas que funcione sem internet. Já existe banco local no projeto. Quero criar, editar, pesquisar e apagar nota, e depois sincronizar quando a conexão voltar, sem perder edição local." )],
        "request": "Gera um prompt para criar no meu app Android uma tela de notas que funcione sem internet. Já existe banco local no projeto. Quero criar, editar, pesquisar e apagar nota, e depois sincronizar quando a conexão voltar, sem perder edição local.",
        "context": "App Android existente com banco local. As ações são criar, editar, pesquisar e apagar. A sincronização ocorre quando a rede volta e não pode descartar edição local silenciosamente.",
        "objective": "Entregar a jornada de notas local e o comportamento de sincronização compatível com a arquitetura presente.",
        "steps": ["Inspecione o banco, repositórios, estados de rede e sincronização existentes; identifique qual componente é dono de cada gravação.", "Implemente criação, edição, pesquisa e exclusão usando a fonte local para que leitura e escrita continuem disponíveis sem internet.", "Indique de modo verdadeiro se uma nota está salva localmente, pendente ou sincronizada, seguindo os estados já usados no projeto.", "Ao reconectar, envie apenas o necessário e respeite a estratégia de conflito existente. Se o projeto não tiver regra de conflito, não escolha silenciosamente qual versão vence; mostre a decisão necessária.", "Trate falha de gravação local separadamente de falha remota. Uma falha de rede não deve apagar nem ocultar uma nota que já foi salva localmente."],
        "limits": ["Não substitua o banco local nem adicione outro serviço remoto.", "Não invente resolução de conflito ou sincronização em segundo plano se isso não existir.", "Preserve identificadores e dados anteriores."],
        "checks": ["Percorra criar e reabrir nota sem rede, pesquisar, editar, excluir e reconectar.", "Relate limites de validação se o servidor ou as credenciais reais não estiverem disponíveis."],
    },
    {
        "id": "EX-004", "file": "04-app-agendamento-pergunta.jsonl", "category": "app",
        "turns": [
            ("user", "Faz um prompt pra IA criar um app de agendamento de consultas, com horários livres e confirmação."),
            ("assistant", "A confirmação precisa fazer uma reserva real por uma API que já existe, ou o app é apenas uma demonstração local sem reserva real?"),
            ("user", "Precisa ser real. A API e a autenticação já estão no projeto; a IA deve ler o que já existe e não criar outro backend."),
        ],
        "request": "Faz um prompt pra IA criar um app de agendamento de consultas, com horários livres e confirmação.",
        "context": "A pessoa confirmou que a reserva deve ser real e que API e autenticação já existem no projeto. Não criar um segundo backend.",
        "objective": "Implementar consulta de horários e criação de reserva pelo contrato existente, com confirmação baseada na resposta real.",
        "steps": ["Inspecione endpoints, modelos, autenticação e fluxo de erros já existentes antes de construir telas.", "Mapeie a sequência de escolher serviço ou profissional, consultar horários disponíveis, selecionar um horário e confirmar a reserva.", "Use a resposta atualizada da API para horários. Trate um horário que deixou de estar disponível entre consulta e confirmação.", "Mostre confirmação somente depois de a API confirmar e associe a resposta ao horário e à pessoa corretos.", "Proteja contra envio duplicado quando a pessoa tocar mais de uma vez ou repetir a solicitação após uma falha ambígua.", "Mantenha telas de vazio, carregamento e erro ligadas ao estado real da consulta."],
        "limits": ["Não invente endpoints, campos, tokens ou regras clínicas.", "Não crie backend, login ou integração de calendário.", "Não exponha dados pessoais ou informações de consulta em logs."],
        "checks": ["Verifique contratos e testes já disponíveis para sucesso, horário indisponível, falha de autenticação e repetição de envio.", "Se não houver ambiente de API de teste, não crie uma reserva real para validar; registre a limitação."],
    },
    {
        "id": "EX-005", "file": "05-bug-crash-pergunta.jsonl", "category": "bug",
        "turns": [
            ("user", "Cria um prompt pra outra IA corrigir o crash que acontece na primeira abertura do app. Ele fecha antes de aparecer a tela inicial. Corrigir só a causa."),
            ("assistant", "Qual mensagem ou stack trace aparece no crash? Envie também o trecho do log desde o início da falha e diga o que você fez imediatamente antes de o app fechar. Sem isso, o prompt teria que adivinhar a causa."),
            ("user", "É Android. No Logcat aparece FATAL EXCEPTION: main e NullPointerException em DashboardViewModel.loadInitialData, na linha que acessa profile.id. Acontece só numa instalação nova, antes de cadastrar perfil."),
        ],
        "request": "Cria um prompt pra outra IA corrigir o crash que acontece na primeira abertura do app. Ele fecha antes de aparecer a tela inicial. Corrigir só a causa.",
        "context": "Android. O Logcat informa NullPointerException em DashboardViewModel.loadInitialData ao acessar profile.id. O cenário é instalação nova antes de existir perfil. A causa ainda deve ser confirmada no código.",
        "objective": "Confirmar e corrigir somente a causa do crash na inicialização sem quebrar o estado legítimo de perfil ainda inexistente.",
        "steps": ["Inspecione o ViewModel, a origem de profile, o contrato do repositório e o caminho de primeira abertura antes de editar.", "Confirme como o projeto representa ausência de perfil e em qual etapa profile deveria ser criado ou carregado.", "Siga a exceção da inicialização até o acesso a profile.id. Verifique se ausência é estado válido nesse ponto ou se há falha de carregamento anterior.", "Corrija o primeiro ponto comprovado de divergência. Não invente perfil padrão nem esconda a exceção com captura genérica.", "Mantenha o fluxo de instalação nova, o perfil existente e falha real de armazenamento distinguíveis.", "Preserve navegação, textos e regras fora da inicialização."],
        "limits": ["O stack trace sugere uma referência nula, mas não prova sozinho por que ela está nula; confirme no código.", "Não reescreva o ViewModel ou a tela inicial.", "Não diga que reproduziu ou compilou se isso não ocorreu."],
        "checks": ["Verifique primeira abertura sem perfil, abertura com perfil existente e falha real ao carregar perfil.", "Use somente testes e comandos existentes; relate os que foram realmente executados."],
    },
    {
        "id": "EX-006", "file": "06-bug-dados-offline.jsonl", "category": "bug",
        "turns": [("user", "Gera um prompt pra IA corrigir isso no app: quando a internet cai, a lista deve mostrar o último conteúdo salvo no celular e avisar que a atualização falhou. Hoje fica uma tela de erro vazia. É um app Android e o banco local já tem os dados. Não mudar os textos que já existem para outros estados." )],
        "request": "Gera um prompt pra IA corrigir isso no app: quando a internet cai, a lista deve mostrar o último conteúdo salvo no celular e avisar que a atualização falhou. Hoje fica uma tela de erro vazia. É um app Android e o banco local já tem os dados. Não mudar os textos que já existem para outros estados.",
        "context": "Android com dados locais persistidos. Sem internet, a lista deveria mostrar o último conteúdo local e comunicar falha de atualização. O estado atual é uma tela vazia de erro. Textos de outros estados devem ser preservados.",
        "objective": "Manter conteúdo local visível quando a busca remota falhar e distinguir essa falha do estado sem dados locais.",
        "steps": ["Inspecione a consulta da tela, o repositório local, a chamada remota e o modelo de estados antes de editar.", "Siga a ordem atual de leitura e atualização e identifique se a tela descarta resultado local ao receber erro de rede.", "Ajuste a seleção e publicação do estado no ponto mínimo necessário: conteúdo local continua visível; falha de atualização fica indicada em estado separado.", "Diferencie cache vazio de cache com dados, falha remota de falha local e conteúdo local de conteúdo atualizado, conforme o que o projeto consegue saber.", "Preserve textos existentes fora do estado solicitado e não informe sincronização concluída quando a rede falhou.", "Considere nova tentativa ou retorno da rede sem piscar a tela vazia nem duplicar registros."],
        "limits": ["Não invente o texto do aviso: reutilize strings existentes ou peça a string aprovada se não houver uma.", "Não altere esquema ou camada de persistência sem evidência de que isso é necessário.", "Não substitua dados locais por uma lista vazia devido apenas a erro remoto."],
        "checks": ["Verifique cache com itens e falha de rede, cache vazio e retorno da rede.", "Relate testes e comandos somente se foram executados."],
    },
    {
        "id": "EX-007", "file": "07-bug-duplicacao-envio.jsonl", "category": "bug",
        "turns": [("user", "Preciso de um prompt pra corrigir um bug no formulário web. Se a pessoa toca duas vezes em salvar porque a tela demora, aparecem dois pedidos iguais no servidor. A API aceita uma chave de idempotência, mas quero que a IA confirme no contrato como usar. Não desativar o botão para sempre quando der erro." )],
        "request": "Preciso de um prompt pra corrigir um bug no formulário web. Se a pessoa toca duas vezes em salvar porque a tela demora, aparecem dois pedidos iguais no servidor. A API aceita uma chave de idempotência, mas quero que a IA confirme no contrato como usar. Não desativar o botão para sempre quando der erro.",
        "context": "Formulário web com duplicação de pedidos após dois envios rápidos. A pessoa informa que existe chave de idempotência, mas exige confirmação do contrato. Após erro, o botão deve voltar a permitir ação válida.",
        "objective": "Impedir pedidos duplicados dentro do contrato real e manter o formulário recuperável depois de falha.",
        "steps": ["Inspecione o formulário, o estado de envio, o cliente HTTP e a documentação ou implementação da API.", "Determine se a chave de idempotência é por tentativa lógica ou por pedido, como é enviada e por quanto tempo o servidor a reconhece.", "Impeça dois envios concorrentes na interface e use a chave conforme o contrato confirmado; não gere uma chave diferente para duas cópias da mesma ação.", "Mapeie sucesso, falha certa e resultado ambíguo de rede. Não permita repetição insegura quando o servidor pode já ter aceitado a ação.", "Restaure o formulário para estado utilizável depois de falha recuperável e preserve os dados digitados.", "Não modifique semântica do endpoint nem trate bloqueio visual como substituto da idempotência no servidor."],
        "limits": ["Confirme o contrato antes de usar a chave mencionada.", "Não invente campo, cabeçalho ou prazo de retenção.", "Mantenha validações e textos existentes."],
        "checks": ["Cubra dois toques rápidos, sucesso, erro antes do envio e resposta perdida depois de o servidor processar.", "Use ambiente de teste ou mocks locais; não crie pedidos reais sem autorização."],
    },
    {
        "id": "EX-008", "file": "08-bug-lista-antiga.jsonl", "category": "bug",
        "turns": [("user", "Monta o prompt pra corrigir: depois de trocar de conta, a tela ainda mostra por alguns segundos os dados da conta anterior. O app é React, a lista vem de uma chamada assíncrona e a troca de conta já limpa o token. Quero entender se é estado antigo ou resposta atrasada antes de corrigir." )],
        "request": "Monta o prompt pra corrigir: depois de trocar de conta, a tela ainda mostra por alguns segundos os dados da conta anterior. O app é React, a lista vem de uma chamada assíncrona e a troca de conta já limpa o token. Quero entender se é estado antigo ou resposta atrasada antes de corrigir.",
        "context": "App React. Após trocar conta, a tela mostra dados da conta anterior por alguns segundos. A lista usa chamada assíncrona e o token anterior é limpo. A pessoa pede investigação entre estado retido e resposta atrasada.",
        "objective": "Identificar a origem dos dados antigos e impedir exposição transitória de dados da conta anterior.",
        "steps": ["Siga o evento de troca de conta, invalidação do estado, cancelamento da requisição anterior e carregamento da nova conta.", "Verifique se dados antigos são mantidos intencionalmente durante carregamento ou se resposta tardia volta a publicá-los.", "Confirme que cada resultado está associado à identidade da solicitação e à conta ativa antes de atualizar a interface.", "Faça a limpeza ou proteção no menor ponto correto, respeitando cache separado por conta quando ele existir.", "Evite mostrar dados de outra conta enquanto o novo conteúdo carrega. Preserve uma indicação de carregamento coerente.", "Analise troca rápida entre duas contas e saída da tela durante a requisição."],
        "limits": ["Não presuma que limpar token também limpa cache ou cancela tarefas.", "Não apague dados permanentes nem modifique o mecanismo de autenticação sem necessidade comprovada.", "Não introduza atraso artificial."],
        "checks": ["Verifique troca de conta com resposta nova mais rápida que a antiga e com a resposta antiga chegando por último.", "Diferencie evidência confirmada de hipótese e relate verificações reais."],
    },
    {
        "id": "EX-009", "file": "09-bug-sem-detalhes-pergunta.jsonl", "category": "bug",
        "turns": [
            ("user", "Faz um prompt pra IA corrigir o erro do meu projeto."),
            ("assistant", "Qual erro aparece e o que você fazia quando aconteceu? Cole a mensagem completa ou o trecho do log e diga qual resultado esperava. Sem essa informação eu teria que inventar o problema."),
        ],
        "request": "Faz um prompt pra IA corrigir o erro do meu projeto.",
        "no_final_prompt": True,
    },
    {
        "id": "EX-010", "file": "10-bug-resposta-atrasada-pergunta.jsonl", "category": "bug",
        "turns": [
            ("user", "Gera um prompt pra corrigir o bug da busca."),
            ("assistant", "O que a busca faz de errado? Diga o resultado atual e o esperado e, se puder, cole um exemplo da pesquisa e dos dados exibidos. Assim eu não invento a causa."),
        ],
        "request": "Gera um prompt pra corrigir o bug da busca.",
        "no_final_prompt": True,
    },
    {
        "id": "EX-011", "file": "11-criar-filtros.jsonl", "category": "feature",
        "turns": [("user", "Escreve um prompt pra IA adicionar busca por nome e filtro por status na lista de clientes que já existe no meu painel web. O filtro precisa combinar com o texto, limpar os dois juntos e mostrar mensagem de nenhum resultado. Não mexer em cadastro nem no visual das outras telas." )],
        "request": "Escreve um prompt pra IA adicionar busca por nome e filtro por status na lista de clientes que já existe no meu painel web. O filtro precisa combinar com o texto, limpar os dois juntos e mostrar mensagem de nenhum resultado. Não mexer em cadastro nem no visual das outras telas.",
        "context": "Painel web existente. Na lista de clientes, busca por nome e filtro por status devem atuar em conjunto, ter ação para limpar os critérios e estado sem resultado. Cadastro e outras telas ficam fora do escopo.",
        "objective": "Conectar busca e filtro aos dados e estado existentes sem alterar cadastro ou telas não relacionadas.",
        "steps": ["Inspecione a lista atual, a origem dos clientes, o estado dos filtros e os componentes visuais existentes.", "Defina como texto e status se combinam e garanta que limpar os critérios restaura a lista original.", "Conecte os controles ao resultado real; não crie lista local paralela nem altere o contrato de busca sem necessidade.", "Mostre ausência de resultados somente quando a consulta concluiu sem correspondências, distinguindo carregamento e erro.", "Preserve cadastro, rotas e estilos das outras telas."],
        "limits": ["Não mude operações de criar, editar ou excluir cliente.", "Não acrescente filtros além de nome e status.", "Use textos existentes; se a mensagem necessária não existir, peça o texto aprovado ou siga o padrão da tela."],
        "checks": ["Verifique busca sozinha, status sozinho, combinação, limpeza e nenhum resultado.", "Relate somente comandos realmente executados."],
    },
    {
        "id": "EX-012", "file": "12-refatoracao-pergunta.jsonl", "category": "refactor",
        "turns": [
            ("user", "Faz um prompt pra IA separar aquele arquivo grande em vários."),
            ("assistant", "Qual arquivo ou caminho você quer separar e qual regra deve continuar igual durante a refatoração? Sem o alvo e o comportamento que precisa ser preservado, o prompt ficaria amplo demais."),
        ],
        "request": "Faz um prompt pra IA separar aquele arquivo grande em vários.",
        "no_final_prompt": True,
    },
    {
        "id": "EX-013", "file": "13-refatoracao-com-limites.jsonl", "category": "refactor",
        "turns": [
            ("user", "Crie um prompt para refatorar app/src/main/java/ChatScreen.kt, que tem a tela e várias funções auxiliares."),
            ("assistant", "O que pode mudar e o que precisa ficar exatamente igual?"),
            ("user", "Separar só as funções auxiliares em arquivos adequados. Manter strings, cores, layout, nomes públicos e comportamento. Não compilar agora."),
        ],
        "request": "Crie um prompt para refatorar app/src/main/java/ChatScreen.kt, que tem a tela e várias funções auxiliares.",
        "context": "Alvo informado: app/src/main/java/ChatScreen.kt. A mudança permitida é extrair funções auxiliares. Strings, cores, layout, nomes públicos e comportamento devem ser preservados. A pessoa proibiu compilação nesta etapa.",
        "objective": "Separar funções auxiliares de modo localizado e manter equivalência comportamental sem compilar.",
        "steps": ["Leia o arquivo alvo e localize consumidores, visibilidade, dependências e convenções de pacotes antes de mover qualquer função.", "Agrupe apenas funções auxiliares coesas e preserve assinaturas públicas, imports necessários, ordem de efeitos e chamadas existentes.", "Atualize referências diretamente afetadas e confirme que nenhum comportamento ou recurso visual foi alterado.", "Mantenha a tela no arquivo de origem se isso respeitar a organização atual; não divida por tamanho sem coerência de responsabilidade.", "Compare a lista de strings, cores, layout e símbolos públicos antes e depois da refatoração."],
        "limits": ["Não altere strings, cores, layout, regras ou nomes públicos.", "Não compile nem rode build nesta tarefa.", "Não refatore arquivos não relacionados."],
        "checks": ["Faça apenas inspeção estática e comparação do diff, sem compilar.", "Informe que compilação não foi executada porque a pessoa a proibiu."],
    },
    {
        "id": "EX-014", "file": "14-testes-formulario.jsonl", "category": "tests",
        "turns": [("user", "Faz um prompt pra outra IA testar o formulário de cadastro. O campo idade aceita 18 até 120 inclusive, email precisa ter formato válido e quando dá erro os outros campos continuam preenchidos." )],
        "request": "Faz um prompt pra outra IA testar o formulário de cadastro. O campo idade aceita 18 até 120 inclusive, email precisa ter formato válido e quando dá erro os outros campos continuam preenchidos.",
        "context": "Formulário de cadastro. Idade válida de 18 a 120, inclusive. Email deve obedecer ao validador do projeto. Erro de validação não pode limpar os outros campos.",
        "objective": "Adicionar ou executar cobertura dos limites e da preservação dos valores no formulário, conforme pedido.",
        "steps": ["Inspecione o formulário e o framework de testes existente para localizar como os campos são validados.", "Cubra idades 17, 18, 120 e 121, além de email válido e inválido conforme o contrato já adotado.", "Submeta uma entrada inválida e confirme que os outros valores digitados continuam visíveis.", "Observe a mensagem e o estado de envio sem acoplar o teste a detalhes visuais que não fazem parte do requisito.", "Use dados e dependências locais e mantenha os casos determinísticos."],
        "limits": ["Não altere regra de produção para acomodar um teste.", "Não invente uma expressão de email diferente da implementação definida pelo projeto.", "Não use serviços externos."],
        "checks": ["Execute somente os testes ou comandos existentes e permitidos.", "Informe casos cobertos e resultado real."],
    },
    {
        "id": "EX-015", "file": "15-api-sem-contrato-pergunta.jsonl", "category": "api",
        "turns": [
            ("user", "Crie um prompt para conectar meu app a uma API de pagamento."),
            ("assistant", "Qual provedor ou documentação da API a outra IA deve seguir? A integração muda conforme autenticação, endpoints e regras do provedor; não vou inventar esses dados."),
        ],
        "request": "Crie um prompt para conectar meu app a uma API de pagamento.",
        "no_final_prompt": True,
    },
    {
        "id": "EX-016", "file": "16-api-contrato-fornecido.jsonl", "category": "api",
        "turns": [
            ("user", "Gera um prompt para adicionar consulta de pedidos à API que já uso. O README do repo tem o endpoint, o token já é tratado pelo cliente HTTP atual e a resposta tem id, status e createdAt. A lista deve paginar de 20 em 20 e tratar 401 e 429."),
        ],
        "request": "Gera um prompt para adicionar consulta de pedidos à API que já uso. O README do repo tem o endpoint, o token já é tratado pelo cliente HTTP atual e a resposta tem id, status e createdAt. A lista deve paginar de 20 em 20 e tratar 401 e 429.",
        "context": "O repositório contém o contrato no README. O cliente HTTP atual cuida do token. A resposta inclui id, status e createdAt. A lista pagina 20 por página e deve tratar 401 e 429.",
        "objective": "Implementar a lista paginada de pedidos usando o contrato e o cliente HTTP existentes.",
        "steps": ["Leia o README e confirme o endpoint, os parâmetros de página e o formato de resposta antes de alterar código.", "Reutilize o cliente HTTP e o mecanismo de token existentes; não copie credenciais para a tela ou logs.", "Mapeie id, status e createdAt para os modelos existentes sem alterar semântica ou formato de data.", "Implemente paginação de 20 em 20 sem duplicar pedidos ou apagar itens já exibidos quando uma página falhar.", "Trate 401 segundo o fluxo de sessão existente e 429 segundo os limites ou cabeçalhos descritos no contrato.", "Mantenha estados de carregamento, fim da lista, erro e nova tentativa distinguíveis."],
        "limits": ["Não invente nomes de parâmetros ou cabeçalhos; confirme no README.", "Não faça chamada a produção sem autorização e ambiente de teste.", "Preserve consumidores e autenticação existentes."],
        "checks": ["Verifique primeira página, próxima página, 401, 429, resposta vazia e repetição segura usando testes disponíveis.", "Relate comandos realmente executados."],
    },
    {
        "id": "EX-017", "file": "17-revisao-sem-arquivo-pergunta.jsonl", "category": "review",
        "turns": [
            ("user", "Faz um prompt para revisar meu código e achar problemas."),
            ("assistant", "Qual arquivo, diff ou repositório a outra IA poderá revisar? Se ainda não tiver anexado, envie o material ou diga onde ele estará disponível para ela."),
        ],
        "request": "Faz um prompt para revisar meu código e achar problemas.",
        "no_final_prompt": True,
    },
    {
        "id": "EX-018", "file": "18-revisao-diff-readonly.jsonl", "category": "review",
        "turns": [("user", "Escreve um prompt para revisar o diff anexado da mudança de autenticação. A IA deve procurar quebra de autorização e vazamento de token. Não pode editar nenhum arquivo. Só relatar problemas comprovados com arquivo, linha, cenário e impacto." )],
        "request": "Escreve um prompt para revisar o diff anexado da mudança de autenticação. A IA deve procurar quebra de autorização e vazamento de token. Não pode editar nenhum arquivo. Só relatar problemas comprovados com arquivo, linha, cenário e impacto.",
        "context": "O diff está anexado. Escopo: autorização e exposição de token. A revisão é somente leitura. Achados precisam de localização, cenário concreto e impacto.",
        "objective": "Revisar a alteração de autenticação sem editar arquivos e registrar apenas problemas sustentados pelo diff e contexto.",
        "steps": ["Leia o diff e o menor contexto necessário para entender identidade, autorização, ciclo do token e consumidores.", "Verifique se cada operação usa identidade confirmada e valida permissão sobre o recurso no lado confiável.", "Procure token em logs, erros, armazenamento e tráfego apenas dentro do código fornecido.", "Para cada achado, cite arquivo e linha ou símbolo, condição para ocorrer e impacto concreto.", "Classifique severidade de forma justificada e separe problema confirmado de risco que depende de informação ausente."],
        "limits": ["Não edite arquivo nem sugira que já aplicou uma correção.", "Não tente explorar serviço ou conta real.", "Não copie o valor de qualquer token encontrado para o relatório."],
        "checks": ["Não execute testes ou chamadas externas sem pedido específico.", "Se não confirmar nenhum problema, declare qual diff e contexto foram revisados."],
    },
    {
        "id": "EX-019", "file": "19-seguranca-revisao-passiva.jsonl", "category": "security",
        "turns": [("user", "Preciso de um prompt para uma IA fazer uma revisão defensiva do armazenamento local de tokens no meu app Android. Pode ler o código do repositório, mas não deve tentar acessar contas nem enviar dados para serviço externo. Quero riscos confirmados e correções sugeridas, sem mostrar os tokens no relatório." )],
        "request": "Preciso de um prompt para uma IA fazer uma revisão defensiva do armazenamento local de tokens no meu app Android. Pode ler o código do repositório, mas não deve tentar acessar contas nem enviar dados para serviço externo. Quero riscos confirmados e correções sugeridas, sem mostrar os tokens no relatório.",
        "context": "Revisão defensiva do código Android autorizado. Escopo: armazenamento local de tokens. Proibido acessar contas ou enviar dados a serviços externos. Relatório não pode revelar tokens.",
        "objective": "Avaliar controles de armazenamento e ciclo de vida dos tokens no código e propor correções localizadas sem expor valores.",
        "steps": ["Inspecione apenas arquivos do repositório relacionados ao armazenamento, leitura, renovação, uso e remoção do token.", "Identifique onde o dado é criado, persistido, protegido, lido, invalidado e eventualmente registrado em log.", "Confirme o comportamento pelo código antes de classificar um risco; indique arquivo e trecho, sem reproduzir o segredo.", "Para cada problema confirmado, explique o impacto e proponha uma correção que mantenha os contratos necessários.", "Separe condições que não puderam ser verificadas, como configuração de produção ou comportamento de biblioteca, de achados confirmados."],
        "limits": ["Não tente login, chamadas de API, exploração ou acesso a contas.", "Não copie tokens ou dados pessoais para o relatório.", "Não altere arquivos nesta revisão."],
        "checks": ["Use somente leitura estática do material autorizado.", "Não afirme validação dinâmica ou teste de invasão."],
    },
    {
        "id": "EX-020", "file": "20-interface-sem-imagem-pergunta.jsonl", "category": "design",
        "turns": [
            ("user", "Gera um prompt para deixar minha tela igual à imagem de referência."),
            ("assistant", "A imagem não chegou nesta conversa. Pode anexá-la? Diga também qual tela do projeto deve ser comparada, para o prompt não inventar elementos visuais."),
        ],
        "request": "Gera um prompt para deixar minha tela igual à imagem de referência.",
        "no_final_prompt": True,
    },
    {
        "id": "EX-021", "file": "21-migracao-banco.jsonl", "category": "migration",
        "turns": [("user", "Monta um prompt para migrar o banco local do app Android para adicionar o campo archived em tarefas. Usuários já têm dados salvos nas versões antigas. O campo deve começar como false e a migração não pode apagar tarefas." )],
        "request": "Monta um prompt para migrar o banco local do app Android para adicionar o campo archived em tarefas. Usuários já têm dados salvos nas versões antigas. O campo deve começar como false e a migração não pode apagar tarefas.",
        "context": "App Android com banco local e dados de versões anteriores. Nova coluna archived nas tarefas, padrão false. A migração deve preservar os registros existentes.",
        "objective": "Adicionar o campo com migração compatível e conservar dados já gravados.",
        "steps": ["Inspecione a versão do banco, entidades, migrations e estratégia de abertura do banco no projeto.", "Confirme qual versão atual e seguinte são usadas e como o framework representa o valor padrão.", "Implemente uma migração incremental que adicione archived com valor false para registros antigos, sem recriar nem limpar tabelas.", "Mantenha leitores e gravações compatíveis no caminho de atualização, conforme a arquitetura existente.", "Trate falha de migração sem informar sucesso ou descartar dados silenciosamente."],
        "limits": ["Não invente versão atual do banco ou número de migration.", "Não use fallback destrutivo nem apague o banco para facilitar a atualização.", "Não altere outros campos ou regras de tarefas."],
        "checks": ["Verifique atualização a partir do esquema antigo, valor false em registros existentes e gravação do novo campo.", "Use testes de migration existentes e informe os que foram executados."],
    },
    {
        "id": "EX-022", "file": "22-acessibilidade-teclado.jsonl", "category": "feature",
        "turns": [("user", "Cria um prompt para outra IA corrigir a navegação por teclado no modal de filtros web. Ao abrir, o foco deve entrar no modal; Tab não pode ir para o conteúdo atrás; Escape fecha; ao fechar, o foco volta ao botão que abriu. Não mudar textos nem aparência." )],
        "request": "Cria um prompt para outra IA corrigir a navegação por teclado no modal de filtros web. Ao abrir, o foco deve entrar no modal; Tab não pode ir para o conteúdo atrás; Escape fecha; ao fechar, o foco volta ao botão que abriu. Não mudar textos nem aparência.",
        "context": "Modal de filtros web existente. Foco entra no modal ao abrir, fica contido durante Tab, Escape fecha e foco retorna ao acionador. Textos e aparência não podem mudar.",
        "objective": "Corrigir o ciclo de foco do modal preservando aparência e conteúdo.",
        "steps": ["Inspecione implementação, biblioteca de modal e ciclo de vida de foco no projeto.", "Guarde o elemento acionador, mova foco para um controle adequado ao abrir, mantenha a navegação dentro do modal e restaure o foco ao fechar.", "Trate Escape conforme comportamento atual e não interfira em elementos que não pertencem ao modal.", "Use semântica e atributos acessíveis existentes no framework, sem duplicar handlers se a biblioteca já oferece o comportamento.", "Verifique abertura, navegação entre controles, fechamento por Escape e restauração do foco."],
        "limits": ["Não altere textos, cores, dimensões ou aparência.", "Não adicione outra biblioteca de modal.", "Preserve fechamento por controles existentes."],
        "checks": ["Use testes acessíveis ou inspeção de teclado já adotados no projeto.", "Relate qualquer comportamento não verificado."],
    },
    {
        "id": "EX-023", "file": "23-build-ci-erro.jsonl", "category": "build",
        "turns": [("user", "Gera um prompt pra corrigir o build da CI. O workflow falha no passo de lint, mas local passa. O log completo está no repositório como artifact da execução. Não atualizar dependências e não alterar regras do lint só pra passar." )],
        "request": "Gera um prompt pra corrigir o build da CI. O workflow falha no passo de lint, mas local passa. O log completo está no repositório como artifact da execução. Não atualizar dependências e não alterar regras do lint só pra passar.",
        "context": "Falha do lint na CI, embora rode localmente. Log completo está no artifact da execução. Não atualizar dependências nem enfraquecer as regras de lint.",
        "objective": "Localizar diferença comprovada entre execução local e CI e corrigir a configuração ou causa sem reduzir a validação.",
        "steps": ["Leia o workflow e obtenha o artifact somente se estiver disponível para a IA destinatária.", "Compare versões, diretório, comando, variáveis e estado de checkout entre CI e documentação local.", "Identifique a primeira diferença que explica a falha pelo log; se o artifact não estiver acessível, solicite o trecho específico.", "Corrija apenas a configuração ou condição divergente confirmada.", "Mantenha as regras de lint e versões de dependências atuais."],
        "limits": ["Não invente o conteúdo do log.", "Não atualize dependências nem desative regras.", "Não publique workflow ou altere secrets de CI."],
        "checks": ["Execute o comando local já documentado se permitido e compare com a CI apenas quando houver evidência de ambos.", "Relate o artifact e comandos realmente consultados."],
    },
    {
        "id": "EX-024", "file": "24-app-habitos.jsonl", "category": "app",
        "turns": [("user", "Preciso de um prompt grande para uma IA fazer um app Android simples de hábitos. Projeto começa do zero. Quero cadastrar hábito diário, marcar o dia, ver calendário mensal e corrigir uma marcação feita errado. Salvar tudo local. Sem login, rede ou notificações." )],
        "request": "Preciso de um prompt grande para uma IA fazer um app Android simples de hábitos. Projeto começa do zero. Quero cadastrar hábito diário, marcar o dia, ver calendário mensal e corrigir uma marcação feita errado. Salvar tudo local. Sem login, rede ou notificações.",
        "context": "App Android novo, hábitos diários, marcação por data, calendário mensal, correção de marcação e persistência local. Login, rede e notificações estão fora do escopo.",
        "objective": "Construir o MVP local de acompanhamento diário de hábitos com histórico corrigível.",
        "steps": ["Confirme quais ferramentas de criação estão disponíveis. Se puder criar o projeto, use versões e padrões disponíveis no ambiente; se não puder, peça o material ou acesso necessário sem fingir que gerou arquivos.", "Defina as telas mínimas para lista de hábitos, cadastro ou edição, registro do dia e calendário mensal.", "Modele hábito e ocorrência por data de forma que corrigir ou desfazer a marcação atualize o histórico sem duplicar o mesmo dia.", "Persista dados localmente e confirme que permanecem depois de fechar e reabrir o app.", "Mostre estados vazios e mensagens de validação necessários sem adicionar recursos não pedidos.", "Mantenha navegação clara e compatível com acessibilidade básica do Android."],
        "limits": ["Não adicione login, rede, notificações, ranking, sequência competitiva ou sincronização.", "Não invente regra de meta semanal; a frequência pedida é diária.", "Mantenha o MVP simples e funcional."],
        "checks": ["Valide cadastrar hábito, marcar dia, desfazer ou corrigir, navegar entre meses e reabrir os dados.", "Relate ferramentas e verificações realmente disponíveis no ambiente."],
    },
]


CASES.extend([
    {
        "id": "EX-025", "file": "25-erro-vago-pergunta.jsonl", "category": "bug",
        "turns": [("user", "Faz um prompt pra corrigir erro."), ("assistant", "Qual erro aparece e o que deveria acontecer? Diga o que aconteceu, em qual ação e, se tiver, cole a mensagem completa ou o trecho do log. Ainda não vou montar o prompt porque falta saber qual problema a outra IA deve corrigir.")],
        "request": "Faz um prompt pra corrigir erro.", "no_final_prompt": True,
    },
    {
        "id": "EX-026", "file": "26-app-tarefas-vago-pergunta.jsonl", "category": "app",
        "turns": [("user", "Gera um prompt pra fazer um app de tarefas."), ("assistant", "Para escrever um prompt executável sem escolher por você: o app é para Android, iOS, web ou outra plataforma? A IA deve continuar um projeto existente ou começar do zero?")],
        "request": "Gera um prompt pra fazer um app de tarefas.", "no_final_prompt": True,
    },
    {
        "id": "EX-027", "file": "27-crash-vago-pergunta.jsonl", "category": "bug",
        "turns": [("user", "Cria um prompt pra outra IA corrigir o crash do meu app."), ("assistant", "Qual mensagem ou stack trace aparece? Diga também quando o app fecha, os passos que levam ao crash e o que deveria aparecer. Se puder, envie o trecho completo do log. Sem esses dados eu teria que adivinhar a causa.")],
        "request": "Cria um prompt pra outra IA corrigir o crash do meu app.", "no_final_prompt": True,
    },
    {
        "id": "EX-028", "file": "28-app-blog-vago-pergunta.jsonl", "category": "app",
        "turns": [("user", "Faz um prompt pra criar um app de blog."), ("assistant", "Em qual plataforma o blog deve funcionar e a IA vai continuar um projeto existente ou criar um projeto do zero? Ainda não vou presumir país, público, idioma ou funções que você não mencionou.")],
        "request": "Faz um prompt pra criar um app de blog.", "no_final_prompt": True,
    },
    {
        "id": "EX-029", "file": "29-app-blog-especificado.jsonl", "category": "app",
        "turns": [("user", "Faz um prompt pra criar um app de blog."), ("assistant", "Em qual plataforma o blog deve funcionar e a IA vai continuar um projeto existente ou criar um projeto do zero?"), ("user", "Web, para continuar meu projeto React. Quero criar, editar, salvar como rascunho, publicar e excluir posts. Só isso por enquanto.")],
        "request": "Faz um prompt pra criar um app de blog.",
        "context": "Projeto React web existente. O escopo confirmado é criar, editar, salvar como rascunho, publicar e excluir posts. A pessoa não informou país, público, categorias, comentários ou integrações.",
        "objective": "Implementar a gestão básica de posts dentro do projeto existente, respeitando o estado de rascunho e publicação.",
        "steps": ["Inspecione rotas, modelos, armazenamento, componentes e padrões visuais do projeto React.", "Implemente criação e edição usando campos e regras encontrados no projeto ou confirmados pela pessoa.", "Permita salvar rascunho e publicar como ações distintas, com o estado visível e persistido corretamente.", "Implemente exclusão pelo fluxo existente e preserve navegação e retorno.", "Trate lista vazia, carregamento, sucesso e falha sem mostrar publicação confirmada antes da persistência.", "Mantenha apenas os recursos pedidos e não altere telas não relacionadas."],
        "limits": ["Não invente que o blog é brasileiro ou voltado a um público específico.", "Não acrescente comentários, categorias, curtidas, login ou integração externa.", "Não escolha tecnologia ou banco novo antes de inspecionar o projeto."],
        "checks": ["Percorra criar, editar, salvar rascunho, publicar, reabrir e excluir um post.", "Use verificações existentes e relate somente o que foi executado."],
    },
    {
        "id": "EX-030", "file": "30-bug-resposta-completa.jsonl", "category": "bug",
        "turns": [("user", "Cria um prompt pra corrigir o crash do app ao abrir a galeria."), ("assistant", "Qual erro aparece no log e o que deveria acontecer ao abrir a galeria?"), ("user", "Android. O Logcat mostra IllegalStateException em GalleryViewModel.loadAlbums. Só ocorre quando ainda não existem álbuns salvos; nesse caso a tela deveria mostrar o estado vazio. O repo está disponível.")],
        "request": "Cria um prompt pra corrigir o crash do app ao abrir a galeria.",
        "context": "App Android com repositório acessível. O Logcat mostra IllegalStateException em GalleryViewModel.loadAlbums. O crash ocorre quando não há álbuns salvos; o resultado esperado é exibir o estado vazio. A causa específica precisa ser confirmada no código.",
        "objective": "Confirmar a origem do crash e representar corretamente a ausência de álbuns, sem esconder outras falhas.",
        "steps": ["Inspecione o ViewModel, a consulta de álbuns, o repositório e a definição do estado vazio.", "Siga o caminho de leitura sem registros e localize a primeira condição que lança a exceção.", "Confirme se ausência de álbuns é um resultado válido ou se o erro indica falha de armazenamento.", "Implemente o estado vazio no ponto correto e mantenha erros reais observáveis e recuperáveis.", "Preserve a exibição e as ações quando houver álbuns e não altere outras telas."],
        "limits": ["Não presuma a causa apenas pelo tipo da exceção.", "Não retorne lista vazia para toda exceção.", "Não invente arquivos adicionais nem declare reprodução sem executá-la."],
        "checks": ["Verifique coleção vazia, coleção com álbuns e falha real de leitura.", "Relate arquivos alterados, comandos executados e casos não verificados."],
    },
    {
        "id": "EX-031", "file": "31-saida-uma-vez.jsonl", "category": "feature",
        "turns": [("user", "Gera um prompt para outra IA adicionar um botão de exportar CSV na tela de pedidos. Use os campos que a tela já mostra. Não quero explicação, repetição do meu pedido nem texto depois do bloco do prompt.")],
        "request": "Gera um prompt para outra IA adicionar um botão de exportar CSV na tela de pedidos. Use os campos que a tela já mostra. Não quero explicação, repetição do meu pedido nem texto depois do bloco do prompt.",
        "context": "Tela de pedidos existente. A exportação usa os campos exibidos e a resposta precisa terminar após o bloco copiável.",
        "objective": "Instruir a IA executora a implementar exportação CSV coerente com a tela atual e seus dados.",
        "steps": ["Inspecione a tela, os campos exibidos, a origem dos pedidos e os padrões de arquivo do projeto.", "Ligue a exportação à consulta atual e respeite filtros ativos se já existirem.", "Gere cabeçalhos claros e escape valores conforme o formato CSV.", "Trate conjunto vazio e falha com o padrão existente.", "Não altere dados de pedidos nem acrescente campos que a tela não mostra."],
        "limits": ["Não copie literalmente a solicitação para o prompt.", "Não acrescente explicação depois do bloco final.", "Não invente campos, caminhos ou bibliotecas."],
        "checks": ["Confira separadores, aspas, acentos e exportação sem resultados com meios existentes.", "Relate somente verificações realmente feitas."],
    },
    {
        "id": "EX-032", "file": "32-app-especificado-sem-citacao.jsonl", "category": "app",
        "turns": [("user", "Preciso de um prompt para outra IA montar no meu app Android existente uma lista de tarefas. Quero criar e editar tarefas, organizar por listas, colocar prazo opcional e salvar local. Sem login ou nuvem. Manter as cores atuais.")],
        "request": "Preciso de um prompt para outra IA montar no meu app Android existente uma lista de tarefas. Quero criar e editar tarefas, organizar por listas, colocar prazo opcional e salvar local. Sem login ou nuvem. Manter as cores atuais.",
        "context": "App Android existente. A pessoa quer criar e editar tarefas, organizar por listas, usar prazo opcional, persistir localmente e manter as cores atuais. Login e nuvem estão fora do escopo.",
        "objective": "Construir a jornada solicitada de tarefas no app atual, usando padrões e persistência existentes.",
        "steps": ["Inspecione navegação, telas, modelos e armazenamento local antes de escolher como implementar.", "Conecte criar e editar tarefa à lista escolhida e ao prazo opcional.", "Garanta que alterações persistidas reapareçam ao reabrir o app.", "Trate formulário inválido, ausência de tarefas, carregamento e erro de armazenamento.", "Mantenha cores e componentes do projeto e limite a mudança à área de tarefas."],
        "limits": ["Não copie literalmente a frase do usuário para o prompt.", "Não acrescente login, nuvem, notificações ou dependência sem necessidade demonstrada.", "Não invente plataforma, arquivos ou dados do projeto."],
        "checks": ["Confira criar e editar, atribuição a lista, prazo vazio ou preenchido e reabertura do app.", "Relate o que foi realmente verificado e qualquer limitação."],
    },
])


def final_prompt(case):
    if case.get("no_final_prompt"):
        return None
    context = case["context"]
    steps = "\n".join(f"{n}. {step}" for n, step in enumerate(case["steps"], 1))
    limits = "\n".join(f"- {item}" for item in case["limits"])
    checks = "\n".join(f"- {item}" for item in case["checks"])
    return f"""Você é a IA responsável por executar a tarefa no projeto real. Trabalhe somente com arquivos, dados, ferramentas e permissões realmente disponíveis nesta conversa. Não invente evidências, caminhos, tecnologias ou resultados.

CONTEXTO RELEVANTE CONFIRMADO NA CONVERSA
{context}

RESULTADO ESPERADO
{case['objective']}

MÉTODO DE TRABALHO
{CATEGORY_METHOD[case['category']]}

ETAPAS PARA ESTA TAREFA
{steps}

LIMITES QUE DEVEM SER PRESERVADOS
{limits}

VERIFICAÇÃO
{checks}
- Não diga que leu arquivos, reproduziu o erro, executou testes, mediu desempenho ou publicou sem ter feito isso.
- Se faltar evidência essencial ou o repositório não estiver acessível, diga exatamente qual arquivo, log, captura ou decisão precisa receber. Não adivinhe.
- Diferencie fatos observados de hipóteses e conclusões.

RESPOSTA FINAL
Informe o resultado visível, os arquivos alterados ou a confirmação de que nenhum foi alterado, o motivo de cada mudança, as verificações realmente executadas e limitações restantes. Não prometa ausência total de erros e não declare sucesso além do que foi confirmado."""


def make_messages(case):
    messages = [{"role": role, "content": content} for role, content in case["turns"]]
    prompt = final_prompt(case)
    if prompt is None:
        return messages
    messages.append({"role": "assistant", "content": f"Segue o prompt:\n{FENCE}text\n{prompt}\n{FENCE}"})
    return messages


def write_examples():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    categories = Counter()
    for case in CASES:
        row = {"id": case["id"], "category": case["category"], "messages": make_messages(case)}
        serialized = json.dumps(row, ensure_ascii=False, separators=(",", ":"))
        if "*" in serialized or "\ufffd" in serialized or "⚙" in serialized:
            raise ValueError(f"Caractere não permitido no exemplo {case['id']}")
        final = next((m["content"] for m in reversed(row["messages"]) if m["role"] == "assistant" and "```text" in m["content"]), None)
        if final is not None:
            if final.count(FENCE) != 2 or not final.startswith(f"Segue o prompt:\n{FENCE}text\n") or not final.endswith(f"\n{FENCE}"):
                raise ValueError(f"Bloco ou encerramento inválido no exemplo {case['id']}")
            if case["request"] in final:
                raise ValueError(f"Pedido copiado literalmente para o prompt no exemplo {case['id']}")
        (OUTPUT / case["file"]).write_text(serialized + "\n", encoding="utf-8")
        categories[case["category"]] += 1
    (ROOT / "gerador" / "PROMPT_BASE.txt").write_text(BASE_PROMPT + "\n", encoding="utf-8")
    manifest = {
        "format": "jsonl-chat-messages-v1",
        "examples": len(CASES),
        "categories": dict(sorted(categories.items())),
        "source": "treinamento/exemplos/*.jsonl",
        "notes": ["Cada exemplo é uma conversa completa ou uma pergunta de esclarecimento ainda sem prompt final.", "Use todas as mensagens. Não corte exemplos em um limite fixo de caracteres.", "O pedido do usuário serve para interpretação e não deve ser copiado literalmente para o prompt final.", "A resposta final encerra imediatamente após um único bloco de código.", "O prompt-base fica em gerador/PROMPT_BASE.txt e não é uma amostra do conjunto."],
    }
    (ROOT / "treinamento" / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Gerados {len(CASES)} exemplos em {len(categories)} categorias.")


if __name__ == "__main__":
    write_examples()
