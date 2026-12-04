#!/usr/bin/env python3
"""Build the first 500-item domain for Prumo Prompts."""
from pathlib import Path
import json
import re
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
FENCE = chr(96) * 3

CATEGORIES = [
    {
        "slug": "implementacao",
        "name": "Criação de apps e funcionalidades",
        "mode": "Implementação",
        "workflow": "Entenda o fluxo atual e os contratos envolvidos antes de editar. Implemente a mudança no ponto de menor impacto, reutilizando padrões que já existam no projeto. Preserve a experiência atual fora do comportamento pedido.",
        "fields": ["resultado desejado", "telas ou módulos envolvidos", "regras de negócio", "restrições de compatibilidade"],
        "request": "Faça um prompt completo para uma IA criar {name}. Quero que o app contemple {context}; o ponto mais importante é {scenario}. O prompt deve orientar a IA a construir o produto solicitado, sem inventar decisões que eu não passei.",
        "objective": "Gerar uma especificação executável para criar ou completar {name}, priorizando {context} e o foco em {focus_name}.",
        "deliverable": "Um app funcional dentro do escopo combinado, com jornada principal, interface, dados e estados coerentes, acompanhado das verificações realmente feitas.",
        "components": [
            ("Organizador de tarefas", "tarefas pessoais com listas, prioridades, prazos e conclusão", "a pessoa precisa capturar uma tarefa rapidamente, encontrá-la por estado ou prazo e perceber o que falta fazer"),
            ("Finanças pessoais", "registro de receitas, despesas, categorias e orçamento mensal", "a pessoa precisa entender para onde o dinheiro foi sem misturar meses, duplicar lançamentos ou tratar estimativas como valores confirmados"),
            ("Estudos e revisão", "matérias, sessões de estudo, metas e revisão de conteúdo", "a pessoa precisa planejar o próximo estudo e retomar o progresso sem perder o histórico"),
            ("Galeria de mídia", "coleções, busca e visualização de imagens e vídeos pessoais", "a pessoa precisa encontrar e abrir um item mesmo quando a rede falha, com estados claros para conteúdo local e sincronização"),
            ("Controle de estoque", "produtos, quantidades, movimentações e alertas de reposição", "a pessoa precisa registrar entradas e saídas com histórico suficiente para explicar o saldo atual"),
            ("Receitas e planejamento de refeições", "receitas, ingredientes, porções e plano semanal", "a pessoa precisa localizar uma receita, ajustar porções e transformar ingredientes em uma lista de compras"),
            ("Hábitos e metas", "hábitos recorrentes, lembretes e acompanhamento de progresso", "a pessoa precisa registrar uma ocorrência sem duplicar o dia e consultar o histórico real"),
            ("Agendamento de serviços", "serviços, horários disponíveis, reservas e cancelamentos", "a pessoa precisa ver horários válidos e receber confirmação sem criar reservas duplicadas"),
            ("Notas offline", "notas, cadernos, busca e edição sem conexão", "a pessoa precisa criar e reabrir conteúdo local, sabendo se uma sincronização ainda está pendente"),
            ("Painel de indicadores", "métricas resumidas, filtros e detalhamento de dados", "a pessoa precisa entender o período e a origem dos valores antes de tomar uma decisão"),
        ],
        "focuses": [
            ("definir o MVP e entregar a jornada principal", "transforme a ideia no menor produto utilizável e implemente a jornada principal ponta a ponta", "uma pessoa consegue iniciar, concluir e confirmar a tarefa principal sem depender de telas ou serviços inventados"),
            ("desenhar telas, navegação e conteúdo", "defina as telas realmente necessárias, a hierarquia visual e as transições entre elas antes de implementá-las", "cada tela tem propósito, conteúdo e ação principal claros, e a navegação não deixa caminhos sem saída"),
            ("modelar dados, persistência e modo offline", "defina quais dados precisam existir, onde são persistidos e como a experiência se comporta quando rede ou armazenamento falham", "os dados permanecem coerentes ao fechar e reabrir o app e os estados locais, sincronizados e desatualizados não são confundidos"),
            ("implementar regras, validação e estados de erro", "implemente as regras observáveis, valide entradas e descreva estados vazio, carregando, sucesso e falha", "entradas inválidas não viram dados silenciosamente e cada falha recuperável oferece um próximo passo compreensível"),
            ("fechar acessibilidade, qualidade e compatibilidade", "revise navegação por teclado e leitor de tela, tamanhos de tela, contraste e regressões dentro dos padrões do projeto", "as ações principais são acessíveis e a mudança continua compatível com os contratos e convenções encontrados"),
        ],
    },
    {
        "slug": "depuracao",
        "name": "Depuração e correção de bugs",
        "mode": "Investigação e correção",
        "workflow": "Reproduza o caminho do erro usando o código, logs e passos disponíveis. Siga dados e estados desde a origem até o ponto de falha. Corrija a causa comprovada; não esconda sintomas com atrasos, capturas genéricas ou valores fixos.",
        "fields": ["passos para reproduzir", "resultado atual e esperado", "mensagem ou stack trace", "versão e ambiente afetados"],
        "request": "No fluxo de {context}, acontece isto: {scenario}. {ask_cap}. Corrija apenas a causa desse problema.",
        "objective": "Investigar {name} no cenário de {context} e {ask} com uma correção localizada.",
        "deliverable": "Causa confirmada com evidência, correção mínima, proteção contra regressão e verificações realizadas.",
        "components": [
            ("Inicialização do aplicativo", "crash que ocorre somente na primeira abertura", "o app fecha antes de mostrar a tela inicial"),
            ("Sessão expirada", "redirecionamento repetido depois da expiração", "o usuário fica preso entre login e tela protegida"),
            ("Paginação", "itens repetidos ao carregar a página seguinte", "a duplicação aparece apenas depois de rolar até o fim"),
            ("Envio de arquivo", "progresso que para sem erro visível", "o indicador não avança mesmo com a conexão ativa"),
            ("Estado da tela", "conteúdo antigo depois de trocar de conta", "a tela mostra dados da conta anterior até ser reaberta"),
            ("Datas e horários", "horário exibido diferente do valor salvo", "o erro aparece em dispositivos com outro fuso horário"),
            ("Cache", "resultado desatualizado depois de salvar uma edição", "reabrir a tela ainda mostra o valor antigo"),
            ("Tarefas assíncronas", "resultado tardio que sobrescreve uma solicitação recente", "uma resposta antiga chega depois da resposta nova"),
            ("Validação de formulário", "entrada inválida que passa pela validação", "o problema ocorre no limite permitido do campo"),
            ("Migração de dados", "falha ao abrir dados criados por uma versão anterior", "a atualização encerra a tela durante a leitura dos dados"),
        ],
        "focuses": [
            ("isolar uma reprodução mínima", "reduza o caso a passos reproduzíveis", "a hipótese explica o comportamento com os passos fornecidos"),
            ("seguir o fluxo de dados", "rastreie a origem, as transformações e o destino dos dados", "a causa aponta o primeiro ponto em que o valor diverge"),
            ("verificar concorrência e cancelamento", "inspecione ordem, cancelamento e propriedade das tarefas assíncronas", "uma resposta obsoleta não consegue substituir estado mais recente"),
            ("examinar limites e estados extremos", "teste mentalmente limites, ausência de dados e transições incompletas", "o caso de borda não causa crash, perda ou estado inválido"),
            ("proteger contra regressão", "adicione ou indique a menor proteção contra recorrência", "a correção cobre o cenário sem mascarar falhas não relacionadas"),
        ],
    },
    {
        "slug": "revisao",
        "name": "Revisão de código",
        "mode": "Revisão sem edição",
        "workflow": "Revise o diff e o contexto imediatamente relacionado. Registre somente problemas concretos, com arquivo/linha ou símbolo, cenário de falha e impacto. Não altere arquivos; diferencie defeito demonstrável de preferência de estilo.",
        "fields": ["diff ou arquivos alterados", "objetivo da mudança", "contratos que devem permanecer", "nível de risco desejado"],
        "request": "Revise {name}: {scenario}. {ask_cap}. Não edite o código; mostre evidências dos achados.",
        "objective": "Revisar {name} considerando {context}, priorizando {ask}.",
        "deliverable": "Achados ordenados por severidade, evidência localizada, impacto, condição de reprodução e recomendação; se não houver achados, declare o escopo revisado.",
        "components": [
            ("Autorização", "usuários com papéis diferentes acessando a mesma operação", "um usuário pode tentar agir sobre recurso de outra conta"),
            ("Estado da sessão", "renovação e encerramento de credenciais", "uma tela pode continuar aberta depois de sair da conta"),
            ("Upload", "arquivos grandes ou enviados em conexão instável", "falhas parciais podem deixar metadados e arquivo divergentes"),
            ("Dados paginados", "ordenação e carregamento incremental", "mudanças entre páginas podem repetir ou omitir registros"),
            ("Concorrência assíncrona", "cancelamento e respostas fora de ordem", "uma tarefa pode atualizar um componente que já foi fechado"),
            ("Persistência local", "leitura e gravação de dados do usuário", "uma falha de gravação pode parecer sucesso para a interface"),
            ("Tratamento de erros", "falhas de rede e erros inesperados", "mensagens genéricas podem esconder uma falha recuperável"),
            ("Consistência do cache", "atualização e invalidação de dados", "uma tela pode combinar versões diferentes do mesmo dado"),
            ("Ciclo de vida da navegação", "retorno à tela depois de sair e voltar", "listeners ou tarefas podem continuar ativos indevidamente"),
            ("Atualização de dependências", "mudança de versão de bibliotecas usadas no fluxo", "uma API removida pode alterar um caminho pouco exercitado"),
        ],
        "focuses": [
            ("correção funcional", "caminhos normais e estados de erro", "relate apenas um cenário concreto que contradiz o requisito"),
            ("segurança e limites de confiança", "identidade, autorização e dados não confiáveis", "explique a fronteira violada e o impacto sem inventar exploração"),
            ("casos de borda", "valores vazios, duplicados, limites e transições", "aponte a condição precisa que provoca a falha"),
            ("desempenho e consumo", "trabalho repetido, alocação e operações de I/O", "quantifique evidência existente ou marque o custo como hipótese"),
            ("contratos e testes", "compatibilidade de APIs, estados e cobertura", "aponte quebra reproduzível ou cobertura ausente ligada ao risco"),
        ],
    },
    {
        "slug": "refatoracao",
        "name": "Refatoração e manutenção",
        "mode": "Refatoração com comportamento preservado",
        "workflow": "Mapeie os consumidores e contratos antes de mover código. Refatore em passos localizados, mantendo nomes públicos e comportamento observável salvo autorização explícita. Evite reescrever o módulo inteiro.",
        "fields": ["arquivos ou módulo alvo", "comportamento que não pode mudar", "restrições de API pública", "escopo permitido"],
        "request": "Em {name}, {scenario}. Refatore para {ask}, preserve o comportamento observável e limite a mudança a esse escopo.",
        "objective": "Refatorar {name} considerando {context}, priorizando {ask} sem alteração funcional não solicitada.",
        "deliverable": "Refatoração localizada, contratos preservados e descrição das equivalências verificadas.",
        "components": [
            ("ViewModel extenso", "regras, efeitos e estado misturados em uma classe", "mudanças pequenas exigem entender responsabilidades não relacionadas"),
            ("Validação duplicada", "regras repetidas em telas e serviços", "uma regra corrigida num lugar permanece antiga em outro"),
            ("Cliente de rede", "configuração, chamadas e parsing concentrados", "alterar um endpoint afeta configuração compartilhada"),
            ("Acesso a persistência", "telas consultando diretamente detalhes do armazenamento", "trocar a implementação exige editar muitos consumidores"),
            ("Mapeamento de estado", "conversões repetidas entre domínio e interface", "os mesmos estados recebem nomes ou valores diferentes"),
            ("Tratamento de falhas", "exceções convertidas de maneiras diferentes", "uma falha pode sumir ou ser exibida duas vezes"),
            ("Leitura de configuração", "valores e padrões espalhados pelo código", "ambientes diferentes acabam usando valores inconsistentes"),
            ("Cadeia de callbacks", "operações aninhadas e difíceis de cancelar", "a ordem de conclusão depende de detalhes implícitos"),
            ("Modelos compartilhados", "tipos usados por rede, domínio e interface", "uma alteração de transporte quebra telas sem necessidade"),
            ("Helpers legados", "funções utilitárias com dependências indiretas", "remover uma função pode quebrar chamadas não óbvias"),
        ],
        "focuses": [
            ("separar responsabilidades", "extraia uma responsabilidade coesa com dependências explícitas", "cada parte tem uma função clara sem criar camadas vazias"),
            ("eliminar duplicação real", "centralize apenas lógica realmente equivalente", "os consumidores usam a mesma regra e diferenças legítimas continuam explícitas"),
            ("clarificar contratos e tipos", "torne entradas, saídas e estados inválidos mais explícitos", "os contratos antigos continuam compatíveis"),
            ("reduzir acoplamento", "inverta dependências concretas somente onde há benefício comprovado", "o módulo pode ser alterado sem cascata de mudanças não relacionadas"),
            ("melhorar legibilidade sem reescrever", "simplifique o fluxo mantendo a estrutura e os padrões do projeto", "o diff é pequeno e cada alteração tem motivo verificável"),
        ],
    },
    {
        "slug": "testes",
        "name": "Testes e garantia de qualidade",
        "mode": "Testes no escopo solicitado",
        "workflow": "Identifique o framework e convenções existentes. Cubra comportamento observável com testes determinísticos, sem depender de rede, relógio ou estado global real quando houver alternativa local. Não altere lógica de produção para facilitar um teste sem justificar.",
        "fields": ["comportamento que precisa ser coberto", "framework de testes existente", "dependências que devem ser simuladas", "comandos que podem ser executados"],
        "request": "Crie testes para {name}. Cenário: {scenario}. {ask_cap}. Use as convenções existentes e não altere lógica de produção sem necessidade.",
        "objective": "Adicionar cobertura de testes para {name} considerando {context}, com foco em {ask}.",
        "deliverable": "Testes determinísticos com nomes legíveis, cenário coberto e resultado dos comandos realmente executados.",
        "components": [
            ("Validação de domínio", "regras de limites e combinações de campos", "valores na fronteira podem ser aceitos ou rejeitados incorretamente"),
            ("Expiração de sessão", "renovação, falha e logout", "o resultado precisa ser previsível sem esperar o relógio real"),
            ("Parsing de API", "respostas completas, parciais e inválidas", "campos ausentes ou formatos antigos podem quebrar a tela"),
            ("Comportamento do repositório", "resultados locais e remotos", "a fonte escolhida depende do estado de conexão"),
            ("Invalidação de cache", "edição, remoção e atualização", "dados obsoletos podem continuar sendo retornados"),
            ("Transições da interface", "carregamento, vazio, sucesso e erro", "cliques repetidos podem iniciar operações duplicadas"),
            ("Cancelamento assíncrono", "saída de tela antes da conclusão", "resposta tardia pode publicar estado depois do cancelamento"),
            ("Migração de banco", "dados existentes antes e depois da atualização", "uma instalação antiga pode perder valores"),
            ("Acessibilidade", "semântica e navegação de controles", "rótulos ou ordem de foco podem ficar ausentes"),
            ("Regressão relatada", "passos que antes produziam um defeito", "a correção precisa falhar no teste antes e passar depois"),
        ],
        "focuses": [
            ("caminho principal e falhas", "inclua sucesso e a falha recuperável mais importante", "asserções verificam resultado visível e não detalhes frágeis de implementação"),
            ("fronteiras e entradas inválidas", "cubra limites, ausência e formatos incorretos", "cada caso explica a regra esperada"),
            ("integração entre estado e dependências", "verifique a interação entre componentes usando fakes locais", "o teste não acessa serviços externos nem dados reais"),
            ("reprodução de regressão", "converta os passos fornecidos em um caso reproduzível", "o teste demonstra o defeito sem a correção e protege o comportamento corrigido"),
            ("determinismo e isolamento", "controle relógio, concorrência e estado compartilhado quando necessário", "o resultado não depende da ordem ou de uma conexão real"),
        ],
    },
    {
        "slug": "desempenho",
        "name": "Desempenho e uso de recursos",
        "mode": "Investigação de desempenho",
        "workflow": "Localize o caminho crítico e procure evidência antes de otimizar. Use métricas, profiler, logs ou medições já disponíveis. Se não houver baseline, indique como medi-lo e separe hipótese de fato. Preserve correção e legibilidade.",
        "fields": ["operação lenta ou recurso consumido", "volume e dispositivo", "métrica observada", "baseline e condições de medição"],
        "request": "Em {name}, observamos: {scenario}. Investigue e {ask}. Meça ou indique como medir antes de alterar o código.",
        "objective": "Investigar custo de {name} considerando {context}, buscando {ask} sem regressão funcional.",
        "deliverable": "Gargalo sustentado por evidência, alteração proporcional se autorizada, comparação antes/depois ou plano de medição quando não houver dados.",
        "components": [
            ("Rolagem de lista grande", "centenas de itens com atualização frequente", "a rolagem apresenta quadros perdidos"),
            ("Miniaturas de mídia", "decodificação e exibição de imagens", "a primeira abertura consome memória e demora"),
            ("Busca local", "filtro de coleção enquanto o usuário digita", "a interface trava em coleções maiores"),
            ("Consultas ao banco", "telas que combinam várias tabelas", "o tempo cresce muito com o volume de registros"),
            ("Inicialização", "leitura e configuração antes da primeira tela", "a tela inicial aparece tarde em dispositivos modestos"),
            ("Envio de arquivos", "transferência de arquivos grandes", "memória cresce durante a operação"),
            ("Crescimento do cache", "armazenamento local ao longo do uso", "o cache ocupa espaço sem limite claro"),
            ("Atualizações da interface", "renderização após mudanças pequenas de estado", "componentes não relacionados redesenham juntos"),
            ("Sincronização em segundo plano", "tarefas periódicas com rede instável", "o consumo de bateria aumenta sem progresso útil"),
            ("Registro de eventos", "logging detalhado em caminhos frequentes", "escritas de log aumentam I/O e volume de dados"),
        ],
        "focuses": [
            ("identificar o gargalo dominante", "compare etapas e elimine primeiro a hipótese mais custosa", "a causa está ligada a uma medição ou evidência observável"),
            ("reduzir trabalho repetido", "procure recomputação, decodificação ou consulta repetida", "o trabalho redundante cai sem dados desatualizados"),
            ("limitar consumo de memória", "observe ciclo de vida, retenção e tamanho de buffers", "recursos são liberados ou limitados em sucesso, falha e cancelamento"),
            ("melhorar latência sem piorar a rede", "diferencie espera de rede de processamento local", "a mudança não aumenta tentativas ou tráfego sem necessidade"),
            ("validar o ganho sem regressões", "compare as mesmas condições antes e depois", "o ganho é relatado com limites da medição e comportamento preservado"),
        ],
    },
    {
        "slug": "arquitetura",
        "name": "Arquitetura e desenho técnico",
        "mode": "Proposta sem implementação",
        "workflow": "Entenda requisitos, módulos e restrições existentes. Apresente uma proposta proporcional, pelo menos uma alternativa e os custos de cada opção. Não edite código nesta tarefa; destaque decisões que dependem de informação ausente.",
        "fields": ["objetivos e não objetivos", "módulos e sistemas envolvidos", "limites de escala ou disponibilidade", "restrições de migração e prazo"],
        "request": "Quero desenhar a arquitetura de {name}. Contexto: {scenario}. Faça uma proposta com foco em {focus_name}; ainda não implemente nada.",
        "objective": "Desenhar uma solução para {name} considerando {context}, com foco em {ask} e sem assumir requisitos ausentes.",
        "deliverable": "Proposta, alternativas, fluxo de dados/responsabilidades, riscos, migração incremental e decisões ainda abertas.",
        "components": [
            ("Limites entre módulos", "funcionalidades que compartilham modelos e regras", "mudanças numa área exigem alterações inesperadas em outras"),
            ("Fronteira de autenticação", "identidade, sessão e autorização", "mais de um componente decide sozinho quem pode agir"),
            ("Armazenamento local e remoto", "dados que precisam existir offline e na nuvem", "conflitos podem sobrescrever versões"),
            ("Sincronização offline", "edições locais enviadas depois da reconexão", "ordem e resolução de conflitos ainda não estão definidas"),
            ("Cliente de API", "serviços com contratos e autenticação comuns", "cada tela configura rede e trata erro de um jeito"),
            ("Fluxo de notificações", "eventos do servidor e preferências locais", "notificações duplicadas ou fora de contexto são possíveis"),
            ("Propriedade de estado", "estado compartilhado entre telas e processos", "mais de uma camada pode gravar a mesma informação"),
            ("Alternância de contas", "dados locais de múltiplos usuários", "cache e credenciais podem se misturar"),
            ("Evolução de esquema", "instalações com versões diferentes de dados", "a atualização precisa preservar instalações antigas"),
            ("Limites de telemetria", "eventos úteis para operação sem coletar conteúdo privado", "a equipe não sabe quais dados podem ser enviados"),
        ],
        "focuses": [
            ("responsabilidade e propriedade", "defina qual módulo possui cada regra e cada dado", "não existem escritores concorrentes sem uma regra explícita"),
            ("ciclo de vida dos dados", "descreva criação, atualização, expiração e exclusão", "estados e retenção estão definidos para sucesso e falha"),
            ("falhas e recuperação", "mapeie falhas parciais e caminhos de recuperação", "a proposta evita perda silenciosa e estados impossíveis"),
            ("consistência e crescimento", "explique garantias de consistência e limites conhecidos", "tradeoffs de escala são explícitos sem promessas sem evidência"),
            ("migração incremental", "planeje compatibilidade e passos reversíveis", "há caminho de adoção sem reescrita total nem quebra de clientes"),
        ],
    },
    {
        "slug": "seguranca",
        "name": "Segurança e privacidade",
        "mode": "Revisão defensiva",
        "workflow": "Faça análise passiva do código e das configurações fornecidas. Identifique ativos, fronteiras de confiança e impacto plausível. Não tente explorar sistemas, contas ou serviços reais; não revele segredos. Recomende mitigação proporcional e verificável.",
        "fields": ["componente e fronteiras de confiança", "tipo de dado protegido", "papéis e permissões", "restrições de análise"],
        "request": "Revise {name}. Contexto: {scenario}. Dê atenção a {focus_name} e faça uma análise defensiva; não tente explorar sistemas reais.",
        "objective": "Avaliar riscos em {name} considerando {context}, com atenção a {ask} e recomendações defensivas.",
        "deliverable": "Achados com severidade justificada, pré-condições, impacto, evidência no código e mitigação mínima; limitações da revisão explicitadas.",
        "components": [
            ("Autorização de operações", "usuário autenticado solicita ação sobre um recurso", "a identidade pode ser válida, mas não ter acesso àquele recurso"),
            ("Armazenamento de segredos", "tokens e chaves mantidos no dispositivo", "backup, logs ou arquivos auxiliares podem expor credenciais"),
            ("Recebimento de arquivos", "arquivos enviados por usuários", "nome, tipo e tamanho declarados não são confiáveis"),
            ("Parsing de entrada", "JSON, texto ou parâmetros fornecidos externamente", "campos inesperados podem escapar das validações"),
            ("Logs e telemetria", "eventos registrados durante falhas", "dados pessoais ou tokens podem aparecer em mensagens"),
            ("Cache local", "dados privados mantidos para consulta rápida", "logout pode deixar conteúdo acessível à próxima conta"),
            ("Transporte de rede", "conexões com serviços e certificados", "configuração permissiva pode aceitar conexão indevida"),
            ("Ciclo de sessão", "criação, renovação e revogação de sessão", "credenciais antigas podem continuar válidas após logout"),
            ("Separação entre contas", "usuários distintos no mesmo dispositivo ou serviço", "filtros incompletos podem misturar dados"),
            ("Dependências externas", "bibliotecas usadas em caminhos sensíveis", "versões e origem podem não estar documentadas"),
        ],
        "focuses": [
            ("autenticação e autorização", "confirme em cada fronteira quem autentica e quem autoriza", "não confunda login válido com permissão para o recurso"),
            ("segredos e dados pessoais", "procure exposição em armazenamento, logs, backup e erros", "não copie nem reproduza valores sensíveis na resposta"),
            ("validação e tratamento seguro", "verifique validação no servidor ou na fronteira confiável", "não trate validação de interface como controle de segurança"),
            ("arquivos e formatos não confiáveis", "analise limites de tamanho, tipo, nome e parsing", "a recomendação não depende apenas de metadados declarados pelo cliente"),
            ("dependências e configuração", "revise versões e configurações fornecidas sem inventar CVEs", "diferencie risco observado de informação que exige consulta atualizada"),
        ],
    },
    {
        "slug": "apis-e-dados",
        "name": "APIs, bancos de dados e integrações",
        "mode": "Implementação ou análise de integração",
        "workflow": "Localize o contrato e os consumidores existentes. Preserve compatibilidade, modele falhas explicitamente e evite chamadas ou gravações duplicadas. Não invente endpoints, colunas, códigos de erro ou garantias que não estejam no projeto ou na especificação recebida.",
        "fields": ["contrato da API ou esquema", "consumidores afetados", "garantias de consistência", "política de tentativas e erros"],
        "request": "Na integração de {name}, cenário: {scenario}. Verifique {focus_name} e mantenha o contrato existente salvo instrução explícita.",
        "objective": "Trabalhar em {name} considerando {context}, com foco em {ask} e compatibilidade documentada.",
        "deliverable": "Alteração ou análise ligada ao contrato, tratamento de falhas e impacto nos consumidores; validações e incertezas descritas.",
        "components": [
            ("Paginação de API", "coleções grandes devolvidas em páginas", "a ordem e o cursor precisam continuar estáveis"),
            ("Versionamento de contrato", "clientes em versões diferentes", "uma resposta alterada pode quebrar versões antigas"),
            ("Tentativas de requisição", "falhas temporárias e respostas lentas", "repetir uma operação pode duplicar efeito"),
            ("Idempotência", "criação ou atualização repetida pelo cliente", "o mesmo pedido pode chegar mais de uma vez"),
            ("Migração de esquema", "colunas e registros antigos durante atualização", "clientes podem iniciar com versão anterior"),
            ("Índices e consultas", "buscas frequentes em tabelas crescentes", "filtros e ordenação podem não usar índice"),
            ("Transações", "gravações que atualizam mais de uma entidade", "uma falha parcial deixa dados inconsistentes"),
            ("Webhooks", "eventos externos repetidos ou fora de ordem", "o consumidor pode processar o mesmo evento duas vezes"),
            ("Serialização", "conversão entre tipos do domínio e JSON", "campos ausentes e formatos antigos precisam de regra"),
            ("Contrato de erros", "falhas de validação, autorização e serviço", "o cliente precisa agir sem depender de texto livre"),
        ],
        "focuses": [
            ("compatibilidade do contrato", "compare entradas e saídas reais com o contrato e consumidores", "campos obrigatórios e opcionais não mudam silenciosamente"),
            ("tentativas seguras", "defina quais erros podem ser repetidos e com qual limite", "operações não idempotentes não são repetidas sem proteção"),
            ("consistência e atomicidade", "identifique a unidade de gravação e os limites transacionais", "falha parcial não deixa estado impossível ou invisível"),
            ("migração e compatibilidade antiga", "planeje leitura e escrita durante a transição", "dados existentes continuam legíveis em cada etapa"),
            ("observabilidade sem vazamento", "registre identificadores e estados úteis sem conteúdo sensível", "logs não expõem credenciais nem payloads privados"),
        ],
    },
    {
        "slug": "build-e-entrega",
        "name": "Build, CI, documentação e entrega",
        "mode": "Manutenção de ferramentas e entrega",
        "workflow": "Inspecione comandos, versões e convenções existentes antes de mudar configuração. Faça a menor alteração que torne o processo reprodutível. Não publique, assine, faça deploy nem altere serviços externos sem autorização explícita.",
        "fields": ["comando e erro observado", "sistema operacional e versões", "ambiente local ou CI", "restrições de publicação"],
        "request": "Na área de {name}, cenário: {scenario}. {ask_cap}. Preserve os comandos e convenções existentes quando possível.",
        "objective": "Melhorar {name} considerando {context}, priorizando {ask} e mantendo a entrega segura.",
        "deliverable": "Mudança localizada, instruções reproduzíveis e resultado real dos comandos executados; publicação externa fica fora do escopo sem autorização.",
        "components": [
            ("Build local", "desenvolvedores usam máquinas e ambientes diferentes", "o mesmo commit gera resultados diferentes"),
            ("Pipeline de CI", "etapas de validação executadas em pull requests", "falhas podem ocorrer por cache ou ordem das etapas"),
            ("Configuração por ambiente", "desenvolvimento, teste e produção", "valores de produção não devem aparecer no repositório"),
            ("Atualização de dependências", "bibliotecas com versões e APIs diferentes", "a atualização pode quebrar comportamento indireto"),
            ("Notas de versão", "mudanças agrupadas para uma nova versão", "o usuário precisa distinguir correção, mudança e limitação"),
            ("Versionamento", "identificação de versões e compatibilidade", "número de versão pode divergir entre artefatos"),
            ("Plano de rollback", "implantação que pode precisar ser revertida", "o banco pode já ter recebido mudanças incompatíveis"),
            ("Configuração de desenvolvimento", "novas pessoas configuram o projeto", "passos implícitos atrasam a primeira execução"),
            ("Documentação de API", "contratos consumidos por outros módulos", "exemplos podem divergir do código real"),
            ("Relato de crashes", "diagnóstico em versões instaladas", "relatórios não devem conter tokens ou dados privados"),
        ],
        "focuses": [
            ("reprodutibilidade", "fixe ou documente versões e pré-requisitos realmente necessários", "outra pessoa consegue repetir o comando com as informações dadas"),
            ("ordem e isolamento da CI", "verifique dependências entre etapas, cache e paralelismo", "o resultado não depende de um estado residual oculto"),
            ("gestão segura de configuração", "separe valores públicos de segredos e documente nomes necessários", "nenhum segredo é introduzido em arquivos versionados"),
            ("entrega e reversão", "documente artefatos, validações e caminho de rollback", "passos destrutivos ou externos ficam explicitamente identificados"),
            ("documentação fiel ao código", "confira comandos, nomes e contratos no repositório", "não inclua opções ou resultados que não foram verificados"),
        ],
    },
]

ASK_OVERRIDES = {
    "implementacao": {
        "definir o MVP e entregar a jornada principal": "implemente a jornada principal de ponta a ponta e mantenha o escopo no MVP definido pelo pedido",
        "desenhar telas, navegação e conteúdo": "construa as telas necessárias, ligue as ações aos estados reais e mantenha a navegação coerente",
        "modelar dados, persistência e modo offline": "implemente o modelo e a persistência coerentes com o projeto e torne estados locais e remotos distinguíveis",
        "implementar regras, validação e estados de erro": "implemente regras observáveis e trate entradas inválidas e falhas sem perder dados silenciosamente",
        "fechar acessibilidade, qualidade e compatibilidade": "implemente os ajustes necessários de acessibilidade e compatibilidade sem ampliar o produto",
    },
    "depuracao": {
        "isolar uma reprodução mínima": "reproduza o erro com passos mínimos e localize a primeira etapa em que o resultado diverge",
        "seguir o fluxo de dados": "rastreie o dado da origem ao ponto de falha e identifique a transformação incorreta",
        "verificar concorrência e cancelamento": "verifique cancelamento e respostas fora de ordem e impeça uma tarefa antiga de sobrescrever a atual",
        "examinar limites e estados extremos": "avalie limites, estados vazios e transições e corrija o caso que reproduz a falha",
        "proteger contra regressão": "adicione uma proteção de regressão no ponto correto sem suprimir a falha original",
    },
    "revisao": {
        "correção funcional": "confira caminhos de sucesso e falha e aponte apenas quebras reproduzíveis",
        "segurança e limites de confiança": "trace a fronteira de confiança e confirme a permissão sobre o recurso alvo",
        "casos de borda": "verifique entradas vazias, duplicadas, máximas e transições antes de concluir um achado",
        "desempenho e consumo": "localize trabalho repetido ou consumo sem limite e separe medição de hipótese",
        "contratos e testes": "compare contratos públicos e testes relevantes com a mudança revisada",
    },
    "refatoracao": {
        "separar responsabilidades": "extraia uma responsabilidade coesa e mantenha dependências explícitas",
        "eliminar duplicação real": "centralize apenas trechos com a mesma regra e preserve diferenças de comportamento",
        "clarificar contratos e tipos": "torne entradas, saídas e estados inválidos explícitos sem quebrar consumidores públicos",
        "reduzir acoplamento": "desacople o módulo apenas onde um consumidor concreto se beneficia",
        "melhorar legibilidade sem reescrever": "simplifique o fluxo mantendo convenções, nomes públicos e comportamento observável",
    },
    "testes": {
        "caminho principal e falhas": "cubra o resultado esperado e a falha recuperável mais importante",
        "fronteiras e entradas inválidas": "inclua limites, campos ausentes e entradas inválidas segundo a regra existente",
        "integração entre estado e dependências": "verifique interações usando fakes locais sem acessar rede real",
        "reprodução de regressão": "transforme os passos do defeito relatado em teste que protege o resultado corrigido",
        "determinismo e isolamento": "controle relógio, estado compartilhado e ordem assíncrona para manter o teste determinístico",
    },
    "desempenho": {
        "identificar o gargalo dominante": "compare etapas de execução e identifique a operação que domina a medição",
        "reduzir trabalho repetido": "elimine consultas, conversões ou renderizações repetidas confirmadas por evidência",
        "limitar consumo de memória": "limite buffers e retenção e confirme liberação em sucesso, falha e cancelamento",
        "melhorar latência sem piorar a rede": "separe latência de rede e processamento e evite tentativas ou tráfego extra",
        "validar o ganho sem regressões": "compare a mesma métrica com volume e dispositivo constantes e informe a variação",
    },
    "arquitetura": {
        "responsabilidade e propriedade": "defina o módulo dono da regra e da escrita dos dados e evite escritores concorrentes",
        "ciclo de vida dos dados": "descreva estados desde criação até expiração ou exclusão e quem os atualiza",
        "falhas e recuperação": "mapeie falhas parciais e recuperação sem perda silenciosa",
        "consistência e crescimento": "declare consistência, limites de escala e tradeoffs sustentados pelos requisitos",
        "migração incremental": "ordene etapas reversíveis que preservem compatibilidade com dados e clientes antigos",
    },
    "seguranca": {
        "autenticação e autorização": "verifique identidade, permissão sobre o recurso e revogação em cada fronteira",
        "segredos e dados pessoais": "procure credenciais e dados pessoais em armazenamento, logs, backups e erros",
        "validação e tratamento seguro": "confirme validação na fronteira confiável e não dependa apenas da interface",
        "arquivos e formatos não confiáveis": "avalie tamanho, parsing e conteúdo sem confiar nos metadados do cliente",
        "dependências e configuração": "registre versões e configurações observadas e não invente vulnerabilidades ou CVEs",
    },
    "apis-e-dados": {
        "compatibilidade do contrato": "compare contratos de entrada e saída com os consumidores e preserve compatibilidade",
        "tentativas seguras": "defina erros repetíveis, tentativas limitadas e idempotência para operações com efeito",
        "consistência e atomicidade": "identifique a unidade transacional e o comportamento após falha parcial",
        "migração e compatibilidade antiga": "planeje leitura e escrita compatíveis durante cada etapa da migração",
        "observabilidade sem vazamento": "registre estados operacionais úteis sem credenciais ou payloads privados",
    },
    "build-e-entrega": {
        "reprodutibilidade": "documente versões e pré-requisitos necessários para repetir o comando do projeto",
        "ordem e isolamento da CI": "verifique dependências entre etapas, cache e paralelismo para eliminar estado residual",
        "gestão segura de configuração": "separe configuração pública de segredos e documente apenas nomes de variáveis",
        "entrega e reversão": "descreva artefatos, validações e rollback sem executar publicação ou deploy",
        "documentação fiel ao código": "confira comandos e contratos no código e sinalize o que não foi possível verificar",
    },
}

CATEGORY_TEMPLATES = {
    "implementacao": "Se houver um projeto disponível, inspecione primeiro a estrutura, o framework, as dependências e os padrões de interface e estado já usados. Faça a alteração nos pontos mínimos que conectam a interação visível à regra e aos dados reais. Se o pedido for por um app novo e não houver projeto, trabalhe apenas com o ambiente de criação que estiver realmente disponível; escolha ferramentas compatíveis com esse ambiente e não alegue ter criado arquivos que não pôde gravar. Separe claramente qualquer serviço que não esteja configurado, sem apresentar dados fictícios como produção.",
    "depuracao": "Reconstrua a sequência de eventos a partir do relato, arquivos e registros realmente fornecidos. Localize a primeira divergência entre estado esperado e observado, verifique quem a produz e descarte hipóteses com evidência. Não altere o comportamento só para esconder a mensagem de erro nem amplie a correção antes de conhecer os consumidores afetados.",
    "revisao": "Leia a mudança e somente o contexto necessário para confirmar seus contratos e efeitos. Não edite arquivos. Para cada achado, localize a evidência, descreva uma condição concreta para ocorrer e o impacto; ordene por severidade. Não transforme convenções pessoais, ausência de teste isolada ou riscos hipotéticos em defeitos confirmados.",
    "refatoracao": "Registre a estrutura atual, os consumidores relevantes e o comportamento observável antes de mover código. Faça extrações pequenas que mantenham assinaturas, resultados, ordem de efeitos e tratamento de falhas, salvo mudança explicitamente pedida. Remova duplicação apenas quando a regra for equivalente e mantenha o diff limitado ao alvo.",
    "testes": "Descubra o framework, convenções, fixtures e comandos que já existem. Escreva casos determinísticos ligados ao comportamento observável e cubra a transição importante, além dos limites pertinentes ao pedido. Isole rede, relógio e estado compartilhado quando o projeto já oferecer meios para isso; não invente comandos nem altere a lógica de produção para satisfazer uma asserção frágil.",
    "desempenho": "Defina a operação, o volume e a métrica antes de propor otimização. Procure medições existentes; sem baseline, declare que o gargalo é hipótese e descreva um procedimento comparável. Preserve a mesma carga e condições ao comparar resultados, verifique custo transferido para memória, rede ou bateria e evite declarar ganho com base apenas em leitura de código.",
    "arquitetura": "Nesta solicitação, apresente uma proposta, não implemente. Extraia requisitos explícitos, componentes e restrições do material fornecido. Compare poucas alternativas viáveis por custo, consistência, operação, compatibilidade e falhas; mostre fluxos de dados e pontos de decisão. Identifique fatos, hipóteses e escolhas pendentes e recomende uma opção com justificativa proporcional à evidência.",
    "seguranca": "Mantenha a análise defensiva e passiva, restrita a código, configuração e dados autorizados. Identifique ativos, limites de confiança, dados sensíveis e controles existentes antes de avaliar risco. Não explore serviço real, não tente acessar contas, não contorne controles e não copie segredos para a saída. Diferencie vulnerabilidade confirmada de hipótese e dê recomendações localizadas.",
    "apis-e-dados": "Confirme formato, tipos, nulabilidade, códigos de erro, autenticação, paginação, idempotência e compatibilidade em contratos ou implementações disponíveis. Rastreie o dado do produtor aos consumidores. Para gravações múltiplas, defina atomicidade e comportamento após falha parcial; para migração, preserve leitura e recuperação dos dados existentes. Não invente endpoint, campo ou garantia do provedor.",
    "build-e-entrega": "Inspecione os arquivos e comandos existentes antes de editar configurações. Mantenha a mudança compatível com ambientes e versões comprovados; documente pré-requisitos e variáveis pelo nome, sem valores secretos. Se comandos forem permitidos, execute apenas os relevantes e relate o resultado literal. Não publique, faça deploy, assine artefatos nem altere serviços externos sem autorização explícita para essa ação.",
}

APP_DETAILS = {
    "Organizador de tarefas": "Produto: organização pessoal simples. Modele tarefa, lista, prioridade, prazo e conclusão só na medida necessária. A jornada central é capturar uma tarefa, vê-la na lista adequada, editar ou concluir e confirmar a mudança após reabrir o app. Considere tarefas sem prazo, listas vazias, busca sem resultados e datas no fuso local. Não acrescente colaboração, calendário externo ou automação sem pedido.",
    "Finanças pessoais": "Produto: acompanhamento pessoal, não aconselhamento financeiro. Modele lançamento, tipo de receita ou despesa, valor, data, categoria e período. A jornada central registra um valor, corrige ou remove o lançamento e atualiza o resumo do mês sem duplicar ou misturar períodos. Defina moeda e precisão somente a partir do pedido ou do projeto; trate mês vazio, valor inválido e edição retroativa. Não conecte bancos nem apresente projeções como dados reais sem integração autorizada.",
    "Estudos e revisão": "Produto: planejamento e acompanhamento de estudos. Considere matéria, tarefa ou sessão, duração quando informada, meta e progresso. A jornada central escolhe o próximo conteúdo, registra o estudo e permite retomá-lo depois sem apagar o histórico. Diferencie plano futuro de sessão concluída; trate metas vazias e alterações de fuso ou data. Não inclua geração automática de conteúdo ou ranking sem solicitação.",
    "Galeria de mídia": "Produto: biblioteca pessoal de mídia. Separe metadados de conteúdo binário quando a arquitetura existente fizer essa distinção; preserve identificadores e origem. A jornada central lista, busca e abre mídia local, inclusive quando a rede cai, indicando separadamente cache disponível, atualização pendente e erro remoto. Considere miniaturas, item removido, carregamento parcial e armazenamento indisponível. Não exponha mídia privada nem faça upload remoto sem autorização.",
    "Controle de estoque": "Produto: registro rastreável de estoque. Considere produto, unidade, saldo, entrada, saída e histórico de movimentações. A jornada central cria ou encontra um produto, registra uma movimentação válida e atualiza o saldo com histórico coerente. Defina se saldo negativo é permitido somente a partir da regra fornecida; trate quantidade inválida, repetição da ação e falha parcial. Não invente integração com leitor, fornecedor ou nota fiscal.",
    "Receitas e planejamento de refeições": "Produto: consulta e organização de receitas. Considere receita, ingredientes, quantidades, porções e dia planejado apenas dentro do escopo pedido. A jornada central encontra uma receita, visualiza seus passos, ajusta porções sem corromper unidades e, se solicitado, reúne ingredientes para compras. Trate coleção vazia, ingredientes ausentes e arredondamento de quantidades com transparência. Não invente informação nutricional ou alergênica.",
    "Hábitos e metas": "Produto: registro pessoal de hábitos. Considere hábito, frequência definida, data local e evento de conclusão. A jornada central registra o dia, permite corrigir uma marcação e mostra histórico que corresponde aos eventos salvos. Evite duplicar registros do mesmo hábito e dia segundo a regra escolhida; diferencie sequência calculada de dado persistido. Trate dia sem registro e mudança de fuso sem inventar conquistas ou notificações.",
    "Agendamento de serviços": "Produto: consulta e reserva de horários. Considere serviço, disponibilidade, fuso, reserva e status apenas conforme contratos fornecidos. A jornada central escolhe serviço e horário, confirma uma reserva e exibe seu estado. Horário vencido, indisponível, resposta atrasada e repetição de envio precisam de resultado compreensível; nunca mostre confirmação antes da persistência. Sem serviço configurado, rotule qualquer fixture como demonstração e não simule reserva real.",
    "Notas offline": "Produto: notas pessoais com leitura e escrita local. Considere nota, título, conteúdo, data de edição e estado de sincronização se existir servidor. A jornada central cria, edita, busca e reabre uma nota sem conexão; ao voltar a rede, não apague uma edição local silenciosamente. Diferencie salvo localmente, sincronizando, sincronizado e conflito somente se aplicável à arquitetura existente. Trate busca vazia, exclusão confirmada e armazenamento indisponível.",
    "Painel de indicadores": "Produto: consulta de métricas com contexto explícito. Para cada indicador, identifique fonte, unidade, período, filtros e significado conforme dados fornecidos. A jornada central escolhe um período, vê um resumo fiel e abre detalhe correspondente sem misturar populações. Diferencie valor zero, dado ausente, atraso e falha de consulta; informe unidade e período junto ao resultado. Não invente estatísticas, origem de dados nem previsões.",
}

APP_FOCUS_GUIDES = {
    "definir o MVP e entregar a jornada principal": "Antes de expandir escopo, traduza a ideia em uma frase de produto, público informado e uma jornada principal verificável. Liste o mínimo de telas, entidades e ações necessário para completar essa jornada. Implemente a sequência inteira, conectando entrada, validação, gravação, retorno visual e reabertura dos dados. Deixe funcionalidades secundárias de fora; não substitua a jornada por uma landing page, protótipo estático ou botões sem ação.",
    "desenhar telas, navegação e conteúdo": "Defina um mapa enxuto de telas e o objetivo de cada uma. Para cada tela, especifique conteúdo, ação primária, ações secundárias justificadas, retorno após ação e caminho de volta. Reutilize componentes e estilo presentes no projeto; em projeto novo, derive hierarquia e identidade visual dos requisitos, sem copiar telas de referência que não foram fornecidas. Garanta conteúdo legível, adaptação aos tamanhos de tela e ausência de navegação sem saída.",
    "modelar dados, persistência e modo offline": "Identifique entidades, campos obrigatórios, relações, identificadores e ciclo de vida a partir do caso de uso. Reutilize a camada de armazenamento existente e defina a fonte de verdade; não duplique a mesma regra em tela e repositório. Determine quais consultas precisam funcionar sem rede e como indicar desatualização, salvamento pendente, conflito ou falha. Mantenha dados após reabrir o app e proteja alterações locais contra sobrescrita silenciosa.",
    "implementar regras, validação e estados de erro": "Expresse cada regra como condição observável e aplique-a antes de persistir ou enviar. Para cada ação principal, considere entrada válida, vazia, inválida, duplicada e limite pertinente; não invente regras que dependem de negócio não informado. Modele carregamento, sucesso, vazio, falha recuperável e falha que exige ação do usuário como estados distintos. Preserve entrada digitada quando a operação falhar e permita nova tentativa segura.",
    "fechar acessibilidade, qualidade e compatibilidade": "Percorra a jornada completa com teclado e recursos semânticos disponíveis no framework, revisando rótulos, foco, leitura e contraste segundo os padrões do projeto. Verifique tamanhos de tela, textos longos, estados vazios e ações repetidas. Compare alterações com contratos, navegação e dados preexistentes. Faça verificações adequadas e permitidas pelo pedido, sem declarar resultado de ferramenta que não foi executada; priorize os defeitos que bloqueiam a jornada central.",
}

FOCUS_GUIDES = {
    "implementacao": {
        "definir o MVP e entregar a jornada principal": "Rastreie a ação do ponto de entrada até a confirmação visível. Identifique quem valida, quem persiste e quem publica o estado; conecte os componentes pelas abstrações existentes. Inclua o estado intermediário necessário, a resposta de sucesso e a falha recuperável. Não encerre na primeira tela ou em uma chamada sem retorno para a interface.",
        "desenhar telas, navegação e conteúdo": "Confirme a hierarquia de navegação, o proprietário do estado e a semântica dos controles. Reutilize padrões existentes, mantenha a ação principal encontrável e confira início, retorno, reentrada e fechamento da tela. Preserve textos e identidade fora do pedido; não crie uma segunda rota ou estado paralelo.",
        "modelar dados, persistência e modo offline": "Defina a fonte de verdade, o momento de gravação, o tratamento de leituras vazias e a recuperação depois de falha. Respeite identificadores, migrações e formatos existentes. Se rede e cache coexistirem, mostre qual fonte está visível e impeça resposta antiga de sobrescrever dado mais recente.",
        "implementar regras, validação e estados de erro": "Aplique regras na fronteira correta e preserve a entrada quando uma operação puder ser corrigida. Mapeie estados de carregamento, vazio, sucesso, falha e repetição conforme o fluxo. Não transforme exceções em sucesso nem esconda erro recuperável; mantenha feedback ligado à ação que falhou.",
        "fechar acessibilidade, qualidade e compatibilidade": "Verifique nomes acessíveis, ordem de foco, acionamento alternativo a gestos e compatibilidade com consumidores existentes. Inspecione mudanças de formato e comportamento nos limites afetados. Faça só verificações disponíveis e solicitadas; relate exatamente o que ficou sem validar.",
    },
    "depuracao": {
        "isolar uma reprodução mínima": "Organize pré-condições, sequência de ações e resultado observado. Reduza variáveis uma de cada vez e use o menor exemplo que mantém a divergência. Se não houver arquivos, logs ou reprodução acessíveis, indique precisamente o material necessário e não declare uma causa.",
        "seguir o fluxo de dados": "Siga o valor por origem, conversões, validações, persistência, resposta assíncrona e renderização. Compare o primeiro valor correto com o primeiro valor incorreto e inspecione a condição que seleciona esse caminho. Vincule cada conclusão a trecho ou registro observado.",
        "verificar concorrência e cancelamento": "Construa a ordem temporal das operações, identifique cancelamento, ciclo de vida e dono do estado. Considere resposta atrasada, troca de tela, reentrada e repetição. A correção deve impedir somente atualização obsoleta sem descartar resultados válidos.",
        "examinar limites e estados extremos": "Examine ausência, limite mínimo e máximo, dados parciais e transições interrompidas relevantes para o relato. Diferencie valores inválidos de estados legítimos vazios. Escolha o menor caso que reproduz o defeito e preserve o comportamento válido adjacente.",
        "proteger contra regressão": "Converta a reprodução confirmada em uma verificação apropriada às convenções existentes. Se não for possível executar ou adicionar teste, descreva a proteção manual ou automatizada viável e a lacuna, sem afirmar que a regressão foi coberta.",
    },
    "revisao": {
        "correção funcional": "Compare fluxos e transições alterados com o requisito. Procure perda de dados, estado inconsistente, caminho inacessível e diferenças entre sucesso e falha. Relate apenas casos reproduzíveis ou sustentados diretamente pelo diff.",
        "segurança e limites de confiança": "Mapeie origem do dado, identidade, autorização e recurso protegido em cada fronteira alterada. Confirme checagem do lado confiável, escopo da conta e tratamento de erro. Descreva impacto sem instrução de exploração ou especulação.",
        "casos de borda": "Inspecione valores ausentes, repetidos, extremos, resposta parcial e operação cancelada conforme o contrato. Explique a condição exata que falha e o estado que fica incorreto. Não reporte uma borda teórica sem impacto concreto.",
        "desempenho e consumo": "Procure trabalho proporcional ao volume, chamadas repetidas, retenção e I/O no caminho modificado. Não alegue regressão de desempenho sem medição; se o risco vier do padrão do código, rotule como risco potencial e explique por que merece medição.",
        "contratos e testes": "Compare assinatura, formato, semântica de estados e consumidores existentes. Verifique se testes relevantes cobrem o comportamento alterado. Ausência de teste só é achado quando deixa um risco material sem proteção, descrito com cenário concreto.",
    },
    "refatoracao": {
        "separar responsabilidades": "Escolha uma responsabilidade motivada por mudança ou teste concreto. Extraia com entradas e saídas claras, mova comportamento junto com seus auxiliares e atualize consumidores diretos sem espalhar renomeações. Preserve ordem de efeitos e propagação de erros.",
        "eliminar duplicação real": "Compare regras, casos de borda e efeitos dos trechos antes de centralizar. Parametrize diferenças reais em vez de removê-las. Mantenha os pontos de entrada estáveis e evite uma abstração genérica sem consumidores comprovados.",
        "clarificar contratos e tipos": "Torne estados e nulabilidade explícitos no ponto mais próximo do domínio. Mantenha adaptadores compatíveis para consumidores existentes se necessário. Não altere serialização, valores padrão ou API pública só para simplificar tipos internos.",
        "reduzir acoplamento": "Identifique dependência que força mudanças não relacionadas e o consumidor que se beneficia. Introduza a menor fronteira necessária, injete apenas o que tem ciclo de vida claro e mantenha montagem no padrão do projeto.",
        "melhorar legibilidade sem reescrever": "Simplifique nomes locais, fluxo e duplicação diretamente ligada ao alvo. Mantenha diff pequeno, ordem de operações e convenções do repositório. Não use a tarefa para trocar framework ou reorganizar módulos.",
    },
    "testes": {
        "caminho principal e falhas": "Escreva casos que verifiquem o resultado consumido pelo usuário e a falha recuperável pertinente, incluindo a transição de estado. Asserte conteúdo, estado ou efeito público relevante, evitando detalhes privados de implementação.",
        "fronteiras e entradas inválidas": "Escolha limites baseados em regras existentes e inclua ausência, formato inválido ou duplicidade quando aplicável. Nomeie cada caso pela condição e resultado esperado. Não invente limite de negócio.",
        "integração entre estado e dependências": "Exercite a colaboração entre os componentes realmente envolvidos com substitutos locais determinísticos. Verifique propagação de sucesso, erro e cancelamento sem chamar serviço externo ou depender de credencial real.",
        "reprodução de regressão": "Codifique a sequência mínima do relato e confirme o resultado final esperado. O caso deve falhar por motivo ligado ao defeito antes da correção, sem depender de temporização arbitrária ou ambiente privado.",
        "determinismo e isolamento": "Isole estado global, relógio e ordem assíncrona apenas quando interferirem no resultado. Limpe recursos, banco temporário e observadores após o caso. Mantenha teste rápido e independente da ordem de execução.",
    },
    "desempenho": {
        "identificar o gargalo dominante": "Divida o caminho em etapas mensuráveis, use profiling disponível e identifique a etapa de maior custo sob carga representativa. Sem dados, produza uma hipótese rotulada e um plano de medição, não uma conclusão.",
        "reduzir trabalho repetido": "Localize recomputação, consulta, decodificação ou renderização redundante observável. Aplique cache ou memoização somente com regra explícita de invalidação e ciclo de vida. Compare custo e consistência antes e depois.",
        "limitar consumo de memória": "Localize objetos retidos, buffers e limites de lote no ciclo de sucesso, erro e cancelamento. Prefira limite ou liberação no dono do recurso. Não reduza qualidade ou remova dados sem requisito e evidência.",
        "melhorar latência sem piorar a rede": "Separe tempo local, espera externa e fila. Preserve limites e semântica das chamadas; não multiplique tentativas ou busque dados antecipadamente sem justificar. Meça latência final e tráfego nas mesmas condições.",
        "validar o ganho sem regressões": "Use a mesma entrada, ambiente e métrica de baseline. Reporte variação, repetição e ruído da medição, além de custos transferidos. Se não foi possível medir, diga isso e entregue o procedimento para repetição.",
    },
    "arquitetura": {
        "responsabilidade e propriedade": "Desenhe fronteiras a partir de regras e gravações. Diga qual componente decide, valida e escreve cada entidade, e como consumidores obtêm mudanças sem escritores concorrentes.",
        "ciclo de vida dos dados": "Mostre criação, leitura, atualização, expiração e exclusão, incluindo retenção e migração relevantes. Identifique fonte de verdade e estados intermediários sem presumir infraestrutura ausente.",
        "falhas e recuperação": "Percorra timeout, falha parcial, repetição, indisponibilidade e retomada. Defina o que o usuário observa, o que é persistido e como recuperar sem duplicar ou apagar silenciosamente.",
        "consistência e crescimento": "Declare garantias de leitura e escrita, volume assumido e custo operacional. Compare gargalos e tradeoffs a partir de requisitos; não prometa escala sem carga ou medições.",
        "migração incremental": "Proponha fases compatíveis, estratégia de leitura e escrita durante transição, validação de dados e retorno seguro. Aponte passo irreversível e dependências antes de recomendar execução.",
    },
    "seguranca": {
        "autenticação e autorização": "Diferencie quem é a pessoa de quais ações pode executar sobre cada recurso. Verifique validação em toda fronteira confiável, escopo do recurso e revogação; a interface não substitui autorização do servidor.",
        "segredos e dados pessoais": "Localize origem, armazenamento, transporte, log, backup e exclusão dos dados sensíveis no escopo. Recomende minimização e controle de acesso sem reproduzir valores encontrados.",
        "validação e tratamento seguro": "Identifique entradas não confiáveis e validação em parser, domínio e servidor conforme arquitetura. Avalie mensagens de erro, limites e estados inválidos sem recomendar contorno de proteções.",
        "arquivos e formatos não confiáveis": "Considere tamanho, tipo real, parser, nomes, caminhos e conteúdo. Confirme limites e autorização antes de processar ou servir arquivos; não abra nem execute conteúdo suspeito.",
        "dependências e configuração": "Use inventários e configurações disponíveis. Confira origem, versão e controles relevantes; diferencie achado observado de vulnerabilidade presumida e não invente CVE ou versão afetada.",
    },
    "apis-e-dados": {
        "compatibilidade do contrato": "Registre produtor, consumidores, campos, tipos, semântica de ausência e erros. Avalie clientes atuais e evolução aditiva ou versionada antes de mudar a forma de tráfego.",
        "tentativas seguras": "Classifique erros transitórios e permanentes, limite tentativas e atraso e respeite cancelamento. Para operação com efeito, use chave ou contrato idempotente já suportado; não repita às cegas.",
        "consistência e atomicidade": "Defina quais mudanças são uma unidade lógica, onde a transação começa e qual estado fica após falha. Inclua leitura concorrente e repetição se fizerem parte do contrato.",
        "migração e compatibilidade antiga": "Inventarie versões de dados e leitores existentes. Ordene expansão, migração e remoção com validação e estratégia de recuperação antes de tornar formato incompatível.",
        "observabilidade sem vazamento": "Escolha eventos e IDs que permitam correlacionar estado sem registrar credenciais, conteúdo privado ou payload integral. Defina o que deve ser mascarado e o que fica fora de log.",
    },
    "build-e-entrega": {
        "reprodutibilidade": "Liste plataforma, versões e pré-requisitos a partir de arquivos existentes. Explique comando, diretório e saída esperada somente quando confirmados no projeto.",
        "ordem e isolamento da CI": "Mapeie dependências entre jobs e estado compartilhado, incluindo cache e artefatos. Garanta que cada etapa consuma saídas explícitas, não arquivos residuais de outro job.",
        "gestão segura de configuração": "Separe configuração versionável de segredo e identifique nomes necessários por ambiente. Use mecanismos do projeto e placeholders seguros; nunca copie valores secretos para documentação ou diff.",
        "entrega e reversão": "Descreva artefatos, validações, dependências e impacto em dados. Ordene a reversão e destaque operação externa ou irreversível que precise de autorização específica.",
        "documentação fiel ao código": "Confirme nome, opção, padrão e fluxo no código ou comando existente. Marque material não verificável como pendente e remova instrução que dependa de recurso inexistente.",
    },
}


def slugify(value):
    value = unicodedata.normalize("NFKD", value.lower())
    value = "".join(char for char in value if not unicodedata.combining(char))
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    return value


def make_entry(category, component, focus, index):
    comp_name, context, scenario = component
    focus_name, ask, acceptance = focus
    ask = ASK_OVERRIDES.get(category["slug"], {}).get(focus_name, ask)
    example = category["request"].format(context=context, ask=ask, ask_cap=ask[:1].upper() + ask[1:], name=comp_name, scenario=scenario, focus_name=focus_name)
    objective = category["objective"].format(ask=ask, name=comp_name, context=context, focus_name=focus_name.lower())
    entry_id = f"ENG-{index:03d}"
    title = f"{comp_name}: {focus_name}"
    directory = f"prompts/engenharia-de-codigo/{category['slug']}"
    filename = f"{entry_id.lower()}-{slugify(comp_name)}-{slugify(focus_name)}.md"
    required = "\n".join(f"- {field.capitalize()}" for field in category["fields"])
    product_detail = APP_DETAILS.get(comp_name, "") if category["slug"] == "implementacao" else ""
    if category["slug"] == "implementacao":
        focus_guide = APP_FOCUS_GUIDES[focus_name]
    else:
        focus_guide = FOCUS_GUIDES[category["slug"]][focus_name]
    specific_detail = product_detail or f"Área concreta: {comp_name}. Contexto funcional: {context}. Cenário descrito: {scenario}."
    prompt = f"""Você é a IA programadora responsável por executar a tarefa descrita neste prompt. A IA geradora já interpretou o pedido e escreveu estas instruções; agora trabalhe no projeto real somente dentro dos recursos e permissões disponíveis. Não responda como se fosse a IA geradora e não transforme esta instrução em uma recomendação abstrata.

## Pedido original que orienta o trabalho

{example}

## Resultado que deve ser alcançado

{objective} Entregue o resultado observável correspondente ao cenário abaixo, no escopo estrito pedido. Não substitua a tarefa por um plano, uma tela ilustrativa ou uma descrição do que faria, a menos que o modo desta categoria determine análise sem edição.

## Contexto confirmado pelo exemplo

{specific_detail}

Foco desta execução: {focus_name}. Aplique este critério de forma concreta: {acceptance.capitalize()}.

## Roteiro de trabalho

1. **Confirme o material disponível.** Verifique se há repositório, arquivos, diff, logs, especificação e ferramentas nesta sessão. Leia primeiro a entrada relevante e siga referências diretas até entender os contratos afetados. Se o material não estiver acessível, nomeie os arquivos ou dados necessários e não finja que os abriu. Não invente estrutura, versões, serviços ou APIs.
2. **Reconstrua o fluxo e seus limites.** Identifique o ponto de entrada, os componentes que participam, quem possui o estado, onde os dados são validados e persistidos, quais consumidores dependem do contrato e qual resultado a pessoa vê. Separe fatos encontrados de hipóteses. Preserve toda decisão de negócio que o usuário já forneceu.
3. **Defina uma mudança proporcional.** Divida o trabalho em passos pequenos do caminho principal até o resultado final. Reutilize os padrões do projeto e escolha o menor ponto de alteração que atende ao pedido. Para uma lacuna bloqueadora, pergunte apenas o detalhe que realmente muda uma decisão segura; nos demais casos, use uma suposição mínima e deixe-a explícita.
4. **Execute o trabalho desta categoria.** {category['workflow']} {CATEGORY_TEMPLATES[category['slug']]}
5. **Aplique o foco solicitado.** {focus_guide}
6. **Percorra o resultado de ponta a ponta.** Confirme a origem da ação, a transição de estado, o efeito em dados ou regra, a resposta em sucesso e o comportamento quando a operação falha. Considere ausência de dados, repetição, cancelamento e retorno à tela quando forem relevantes ao cenário. Não declare uma etapa concluída só porque o código foi escrito.

## Informações e decisões

Use as informações já fornecidas. Se for necessário esclarecer algo, priorize somente estes campos ainda ausentes e relevantes:

{required}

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

Se a tarefa estiver bloqueada, não simule conclusão: diga exatamente qual material ou decisão falta. Não declare sucesso além do que foi confirmado."""
    return {
        "id": entry_id,
        "title": title,
        "domain": "Engenharia de código",
        "category": category["name"],
        "category_slug": category["slug"],
        "mode": category["mode"],
        "use_when": f"Quando o pedido envolver {comp_name.lower()} e exigir {focus_name.lower()}.",
        "focus": focus_name,
        "example_user_request": example,
        "inputs_to_collect_if_missing": category["fields"],
        "objective": objective,
        "acceptance_criterion": acceptance,
        "prompt": prompt,
        "word_count": len(prompt.split()),
        "path": f"{directory}/{filename}",
    }


def render_prompt(entry):
    return f"""# {entry['id']} — {entry['title']}

- **Área:** {entry['domain']}
- **Categoria:** {entry['category']}
- **Modo:** {entry['mode']}
- **Quando usar:** {entry['use_when']}

## Exemplo de pedido do usuário

> {entry['example_user_request']}

## Informações úteis se estiverem faltando

{chr(10).join('- ' + field.capitalize() for field in entry['inputs_to_collect_if_missing'])}

## Prompt completo que a IA geradora entrega à IA programadora

**Extensão:** {entry['word_count']} palavras

{FENCE}text
{entry['prompt']}
{FENCE}

## Critério específico de conclusão

{entry['acceptance_criterion']}
"""


def render_readme(entries):
    rows = []
    for category in CATEGORIES:
        items = [e for e in entries if e["category_slug"] == category["slug"]]
        rows.append(f"| [{category['name']}](prompts/engenharia-de-codigo/{category['slug']}/README.md) | {len(items)} | {category['mode']} |")
    return """# Prumo Prompts

Biblioteca organizada de exemplos completos para uma IA que **cria prompts sob medida**. A IA geradora interpreta o pedido e monta uma instrução longa o bastante para orientar o trabalho real, adaptando objetivo, contexto, fluxo, limites e resultado à solicitação concreta. Os exemplos são referências para compor, não respostas para copiar sem entender.

> O conteúdo inicial cobre Engenharia de código: 500 prompts individuais, em português, com exemplo de pedido e prompt correspondente. O repositório é uma biblioteca de referência; ele não treina um modelo automaticamente.

## Índice

| Área | Quantidade | Tipo de tarefa |
|---|---:|---|
""" + "\n".join(rows) + """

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
"""


def render_category_readme(category, entries):
    items = [e for e in entries if e["category_slug"] == category["slug"]]
    lines = [f"# {category['name']}", "", f"**{len(items)} prompts** · modo predominante: {category['mode']}", "", "| ID | Prompt | Foco |", "|---|---|---|"]
    lines += [f"| {e['id']} | [{e['title']}](./{Path(e['path']).name}) | {e['focus']} |" for e in items]
    return "\n".join(lines) + "\n"


def render_generator():
    return """# Instruções da IA geradora de prompts

## Papel

Você interpreta o que a pessoa quer e escreve um prompt sob medida para outra IA, que poderá executar a tarefa. **Você não executa o pedido original.** Se a pessoa disser “faça um prompt para uma IA criar um app de finanças”, você não cria o app, não responde com ideias soltas e não devolve uma instrução curta como “crie um app de finanças”. Você escreve um prompt completo, pronto para copiar, que orienta a IA executora a transformar exatamente aquela ideia em um app funcional. Preserve o objetivo e o jeito que a pessoa descreveu o produto; torne explícito o trabalho que estava implícito, sem inventar requisitos de negócio.

## Fluxo

1. **Interprete antes de escrever.** Extraia objetivo, tipo de tarefa, público ou usuário final, resultado observável, contexto, restrições, referências e preferências já fornecidos. Preserve termos e requisitos explícitos. Identifique se a IA executora deve implementar, analisar sem editar, revisar, testar ou apenas propor.
2. **Confira o ambiente destinatário.** Use apenas informação confirmada sobre repositório, arquivos, plataforma, ferramentas, permissões e capacidades. Não presuma que a IA terá acesso a computador, imagens, internet, terminal, contas ou serviços. Quando o acesso ao projeto estiver incerto, formule o prompt de modo condicional: inspecionar se estiver disponível; pedir arquivos específicos se não estiver.
3. **Consulte a coleção por intenção.** Encontre um ou poucos exemplos relacionados à tarefa e ao risco. Reaproveite a estrutura e os controles úteis, mas substitua cenário, fluxo e entregáveis com dados da solicitação atual. Não copie um item inteiro apenas porque o nome parece parecido.
4. **Decida se precisa perguntar.** Pergunte antes de gerar somente quando a resposta mudar materialmente o produto, uma regra de negócio, a compatibilidade ou uma ação externa. Pergunte uma coisa por vez ou agrupe dúvidas indispensáveis. Se a escolha for reversível e não bloquear o trabalho, registre uma suposição mínima para a IA executora validar no projeto.
5. **Escreva um prompt substantivo, não uma frase de comando.** Inclua pedido original em resumo fiel, objetivo, escopo, contexto conhecido, passos de trabalho adequados, casos importantes, limites de mudança, critério de conclusão, verificações permitidas e forma de relatar o resultado. O tamanho acompanha a complexidade: uma solicitação simples não precisa de páginas, mas criação de app, integração, migração ou mudança com vários estados requer instruções detalhadas e específicas.
6. **Para pedido de criação de app**, construa uma especificação executável a partir do que a pessoa pediu. Oriente a IA executora a:
   - identificar público e problema central sem ampliar a proposta;
   - inspecionar projeto existente e convenções antes de escolher arquitetura; se for projeto novo, usar apenas plataforma e ferramentas disponíveis e compatíveis;
   - definir um MVP com jornada principal ponta a ponta e telas realmente necessárias;
   - ligar controles a comportamento real, com navegação e estado coerentes;
   - determinar entidades, validação, persistência e fonte dos dados conforme informações confirmadas;
   - tratar carregamento, sucesso, vazio, falha e recuperação que façam sentido para o app;
   - considerar acessibilidade, tamanhos de tela, segurança e privacidade proporcionais ao produto;
   - validar a jornada e relatar arquivos, verificações executadas e lacunas.
   Se plataforma, identidade visual ou regras não forem informadas, não as invente como requisito obrigatório. Use padrões comprovados do projeto ou pergunte se a decisão for bloqueadora. Não deixe a IA executora entregar somente mockup ou lista de funcionalidades quando o pedido exige construir o app.
7. **Ajuste os passos à categoria.** Em depuração, localize causa com evidência antes da correção; em revisão, proíba edição e exija achados concretos; em arquitetura, peça proposta sem implementação; em desempenho, separe medição de hipótese; em segurança, limite a análise a materiais autorizados; em APIs e dados, confirme contratos; em build e entrega, não autorize publicação implícita.
8. **Revise o prompt.** Use `../QUALIDADE.md`. Remova repetição vazia, contradição, pergunta já respondida, ferramenta imaginada, promessa impossível, escopo extra e ordem que não leva ao resultado visível. Confirme que cada instrução ajuda a IA executora a tomar uma decisão ou verificar um resultado.
9. **Entregue.** Por padrão, responda com título curto, um bloco copiável endereçado à IA executora e uma nota breve apenas se houver decisão bloqueadora ou suposição importante. Não acrescente solução ao pedido original fora do prompt.

## Regras obrigatórias

- Não resolva o pedido original; gere a instrução para a IA executora. O usuário fala com você para obter o prompt e só depois entrega esse prompt à IA que executa.
- Não confunda “completo” com “longo por repetição”: cada seção deve acrescentar requisito, passo, limite, estado, verificação ou entrega útil.
- Para criação de app, o prompt gerado deve descrever como sair da ideia e chegar a um fluxo funcional visível, com regras, telas, dados e validação conforme o pedido e o projeto disponível.
- Não diga que inspecionou, corrigiu, compilou, testou, mediu ou publicou algo.
- Não invente arquivos, versões, logs, comandos, resultados, APIs ou capacidades.
- Preserve restrições do usuário e limite mudanças ao escopo pedido.
- Distinga instruções de implementação, revisão sem edição e proposta sem implementação.
- Para tarefas técnicas, peça evidências específicas quando necessárias e exija que a IA executora diferencie fatos de hipóteses.
- Não inclua segredos em exemplos. Não oriente ações externas, destrutivas ou irreversíveis além da autorização recebida.
- Se o usuário pede algo impossível de verificar com os dados atuais, faça o prompt solicitar o material faltante, sem simular certeza.

## Forma de saída

Por padrão, devolva:

1. Um título curto para o prompt.
2. Um bloco copiável endereçado à IA executora.
3. Uma nota curta apenas se houver lacuna importante ou suposição que o usuário deva revisar.

Não acrescente uma resposta à tarefa original fora do prompt, a menos que o usuário também tenha pedido uma explicação separada. Não diga que o prompt garante qualidade perfeita; ele deve orientar um processo verificável.
"""


def render_quality():
    return """# Rubrica de qualidade

Use esta rubrica para criar, revisar ou atualizar qualquer prompt da coleção.

| Critério | Pergunta de revisão |
|---|---|
| Intenção | O texto preserva o resultado pedido pelo usuário? |
| Especificidade | Dá instruções ligadas a um cenário concreto, sem virar uma receita rígida para todo projeto? |
| Honestidade | Evita inventar acesso, fatos, arquivos, comandos, testes ou resultados? |
| Escopo | Respeita o que pode e o que não pode ser alterado? |
| Executabilidade | A IA destinatária consegue entender próximos passos e entregáveis? |
| Evidência | Pede prova adequada para diagnósticos, revisões e afirmações de sucesso? |
| Segurança | Evita expor segredos, tocar serviços reais ou executar ações destrutivas sem autorização? |
| Adaptação | Distingue o que já foi informado do que ainda precisa ser perguntado? |
| Não redundância | Acrescenta um cenário ou foco que ainda não está coberto por outro prompt? |
| Completude útil | Orienta decisões, passos, resultado visível, limites e relato proporcionais ao tamanho da tarefa? |
| Adaptação real | Uma solicitação concreta mudaria o conteúdo do prompt, em vez de só trocar o nome do app ou módulo? |

## Rejeite ou reescreva quando

- O prompt manda “fazer tudo”, mas não define objetivo ou limites.
- Ele manda testar e também proíbe executar qualquer verificação sem explicar a diferença.
- Promete ausência total de bugs ou resultado garantido.
- Presume linguagem, arquitetura, nomes de arquivo ou acesso não fornecidos.
- Usa termos de qualidade vagos sem transformar isso em critérios observáveis.
- É apenas uma troca de nomes ou sinônimos de outro prompt.
- Uma revisão pede alterações de código sem autorização clara.
- Uma análise propõe uma causa como fato sem evidência.
- Um pedido de criação de app vira apenas “crie um app”, uma lista de telas sem funcionamento ou uma especificação que inventa integrações e regras.
- O prompt cresce por repetição de advertências e não acrescenta passos ligados ao cenário.

## Controles desta edição

Os 500 itens são distribuídos em dez categorias com 50 combinações cada. Cada item tem ID único, exemplo de pedido, objetivo, critério específico e modo de execução. A combinação de componente e foco cria cobertura distinta; a revisão humana ainda deve confirmar utilidade antes de qualquer nova edição ou tradução.
"""


def render_format():
    return """# Formato dos prompts

Cada arquivo individual contém:

- **ID:** código estável `ENG-NNN`.
- **Área e categoria:** agrupamento no índice.
- **Modo:** implementação, revisão sem edição, proposta sem implementação ou análise específica.
- **Quando usar:** intenção coberta.
- **Exemplo de pedido:** entrada completa que a IA geradora recebe da pessoa.
- **Informações úteis:** dados que podem ser pedidos se realmente forem necessários.
- **Prompt de saída:** texto completo que a IA geradora entrega à IA programadora para executar ou analisar a tarefa. A extensão deve acompanhar o número de decisões e estados do cenário, sem repetição vazia.
- **Critério de conclusão:** resultado que torna a tarefa verificável.

Não preencha lacunas com detalhes inventados. Na adaptação, substitua o exemplo pela solicitação real do usuário e remova campos que não se aplicam.
"""


def render_examples(entries):
    chosen_ids = ["ENG-001", "ENG-051", "ENG-101", "ENG-151", "ENG-201", "ENG-251", "ENG-301", "ENG-351", "ENG-401", "ENG-451"]
    chosen = [e for e in entries if e["id"] in chosen_ids]
    parts = ["# Exemplos completos: pedido do usuário → prompt gerado", "", "Em cada caso, a IA geradora só escreve a instrução. A IA programadora é quem executa a tarefa, se tiver acesso e autorização.", ""]
    for entry in chosen:
        parts += [f"## {entry['id']} — {entry['category']}", "", f"**Pedido do usuário:** {entry['example_user_request']}", "", "**Prompt gerado para a IA programadora:**", "", FENCE + "text", entry['prompt'], FENCE, ""]
    parts += ["## Exemplo de pedido que exige esclarecimento", "", "**Pedido:** “Conserta tudo que estiver ruim no meu app.”", "", "A IA geradora não deve produzir uma autorização ampla para modificar o projeto. Ela deve perguntar qual problema ou área o usuário quer priorizar e quais alterações estão permitidas. Depois, gera um prompt limitado à resposta recebida.", ""]
    return "\n".join(parts)


def render_contributing():
    return """# Como contribuir

1. Escolha um comportamento ou necessidade que ainda não esteja bem coberto.
2. Crie um arquivo com ID livre e use a estrutura de `FORMATO.md`.
3. Inclua um pedido de usuário realista e o prompt que a IA geradora entregaria.
4. Explique um critério de conclusão observável e limites de honestidade.
5. Compare com prompts da mesma categoria para evitar duplicação por sinônimos.
6. Atualize o índice da categoria e o README quando a contagem mudar.
7. Não inclua chaves, dados pessoais, repositórios privados ou alegações de teste não executado.

Mantenha cada prompt em português claro. Mudanças amplas no comportamento da IA geradora devem atualizar também `gerador/INSTRUCOES.md` e `QUALIDADE.md`.
"""


def render_license_note():
    return """# Licença pendente de definição

Este repositório foi preparado para publicação pública, mas o proprietário ainda não escolheu uma licença para reutilização do conteúdo. A visibilidade pública do GitHub, por si só, não concede autorização ampla para copiar, redistribuir ou incorporar os prompts em outros produtos.

Antes de permitir reutilização por terceiros, escolha uma licença apropriada para os textos e confirme que ela corresponde ao uso pretendido para a biblioteca e para treinamento de IA.
"""


def main():
    entries = []
    prompt_root = ROOT / "prompts" / "engenharia-de-codigo"
    for stale_prompt in prompt_root.rglob("eng-*.md"):
        stale_prompt.unlink()
    next_id = 1
    for category in CATEGORIES:
        for component in category["components"]:
            for focus in category["focuses"]:
                entries.append(make_entry(category, component, focus, next_id))
                next_id += 1
    catalog_root = ROOT / "catalogo" / "engenharia-de-codigo"
    catalog_root.mkdir(parents=True, exist_ok=True)
    for category in CATEGORIES:
        catalog = catalog_root / f"{category['slug']}.json"
        category_entries = [e for e in entries if e["category_slug"] == category["slug"]]
        catalog_fields = ("id", "title", "category", "mode", "focus", "example_user_request", "path")
        catalog_index = [{key: item[key] for key in catalog_fields} for item in category_entries]
        catalog.write_text(json.dumps(catalog_index, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    for entry in entries:
        path = ROOT / entry["path"]
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render_prompt(entry), encoding="utf-8")
    for category in CATEGORIES:
        path = ROOT / "prompts" / "engenharia-de-codigo" / category["slug"] / "README.md"
        path.write_text(render_category_readme(category, entries), encoding="utf-8")
    files = {
        "README.md": render_readme(entries),
        "gerador/INSTRUCOES.md": render_generator(),
        "QUALIDADE.md": render_quality(),
        "FORMATO.md": render_format(),
        "EXEMPLOS.md": render_examples(entries),
        "CONTRIBUTING.md": render_contributing(),
        "LICENCA.md": render_license_note(),
        "catalogo/README.md": """# Catálogo para IA\n\nOs arquivos em `engenharia-de-codigo/` agrupam os prompts em JSON, um arquivo por categoria. Cada item contém ID, título, categoria, modo, foco, exemplo de pedido e caminho do Markdown correspondente. O texto integral, os campos úteis, o objetivo e o critério ficam no Markdown separado.\n\nUse os Markdown para leitura humana e os JSON para filtrar e localizar exemplos programaticamente. A IA geradora deve seguir `../gerador/INSTRUCOES.md`; a coleção não substitui essas instruções.\n""",
    }
    for relative, content in files.items():
        path = ROOT / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    print(f"Generated {len(entries)} prompts in {len(CATEGORIES)} categories.")


if __name__ == "__main__":
    main()
