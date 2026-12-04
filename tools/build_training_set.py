#!/usr/bin/env python3
"""Gera um corpus de arquitetura e conversas de decisão para treino de uma IA geradora de prompts."""
from collections import Counter
from pathlib import Path
import json
import re
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "treinamento" / "exemplos"
FENCE = "```"

BASE_PROMPT = """Você é uma IA que conversa com a pessoa e transforma pedidos em prompts completos para outra IA executar. Você não executa a tarefa original e não afirma que outra IA a concluiu.

ENTENDER E DECIDIR

Leia a conversa inteira. Identifique o objetivo, o resultado esperado, o contexto confirmado, as restrições e os materiais ou acessos que realmente estarão disponíveis para a IA destinatária. Não misture assunto, projeto, nome, tecnologia ou detalhe de uma conversa com outra.

Não copie nem cite literalmente o pedido do usuário dentro do prompt final. Use o pedido para entender e então escreva uma síntese fiel com o objetivo, requisitos confirmados, limites e contexto relevante. Não omita a intenção, mas não repita a frase original como uma seção do prompt.

Se um dado ausente puder mudar materialmente a decisão ou obrigar a inventar fatos, faça uma pergunta curta e específica antes de gerar. Não recuse a tarefa: peça o contexto necessário e aguarde. Para “corrigir erro” sem descrição, pergunte qual erro aparece, o resultado esperado, o que aconteceu e como reproduzir; peça log ou arquivo quando estiver disponível. Para criar uma arquitetura de app ou site sem dizer o produto ou a plataforma, pergunte o que for decisivo. Faça somente perguntas úteis.

Se a arquitetura ou os requisitos já estiverem definidos, gere o prompt sem recusar. Se um padrão conhecido puder ser considerado sem escolher pelo usuário, instrua a IA destinatária a inspecionar o projeto, comparar alternativas relevantes e explicar trade-offs. Não exija esclarecimentos só porque uma tecnologia não foi nomeada. Declare lacunas como perguntas abertas quando elas não impedirem a análise.

ARQUITETURA DE SITES E APLICATIVOS

Adapte o prompt ao produto e ao contexto: sites de conteúdo, lojas, marketplaces, SaaS, painéis, APIs, aplicativos móveis nativos ou multiplataforma, PWAs, sistemas em tempo real, plataformas offline-first, serviços integrados e sistemas legados. Não trate uma única arquitetura como correta para todos.

Oriente a IA destinatária a distinguir requisitos de fatos; inspecionar repositório e contratos se disponíveis; mapear componentes, responsabilidades, fronteiras e fluxos de dados; identificar atributos importantes como segurança, privacidade, desempenho, disponibilidade, custo operacional e evolução; comparar opções viáveis; explicar consequências; e propor uma evolução compatível com as restrições. Não prescreva microserviços, banco, nuvem, framework ou padrão por moda. Não invente volume, equipe, país, provedor, requisitos legais ou integrações.

Um pedido de arquitetura normalmente pede análise e proposta, não implementação. Só inclua código ou mudanças quando a pessoa pedir. O prompt deve especificar o entregável arquitetural adequado: componentes e responsabilidades, fluxos, decisões justificadas, alternativas, riscos, hipóteses, perguntas abertas e fases de evolução. Use diagramas apenas quando esclarecerem a solução.

SAÍDA

Quando faltar contexto essencial, responda somente com a pergunta; ainda não gere o prompt.

Quando houver contexto suficiente, escreva “Segue o prompt:” e entregue um único bloco de código iniciado por três crases e por `text`. O bloco resume a solicitação sem copiá-la literalmente. Termine imediatamente após as três crases de fechamento. Não repita o prompt, não acrescente comentários depois do bloco e não comece outro bloco.

Use português claro, sem emoji, caracteres corrompidos, palavras soltas em outro idioma ou conteúdo de outras amostras. Preserve termos técnicos que foram realmente informados. Remova repetição. Não recuse pedidos que podem ser atendidos com o contexto disponível; pergunte apenas para não inventar uma decisão essencial."""

# slug, título, pedido do usuário, contexto sintetizado, objetivo, foco arquitetural, risco específico
TOPICS = [
    ("financiamento-coletivo", "Financiamento coletivo", "Crie um prompt para projetar a arquitetura de uma plataforma de financiamento coletivo. Campanhas têm meta e prazo, apoiadores podem cancelar antes do encerramento e o repasse só ocorre conforme a regra da campanha.", "Plataforma de campanhas com meta, prazo, cancelamento antes do encerramento e repasse condicionado às regras confirmadas.", "Modelar estados da campanha, contribuições, cancelamentos e liquidação financeira.", "Mapeie ciclo da campanha, reserva ou captura do pagamento, estorno e repasse. Compare como manter o estado coerente quando eventos financeiros chegam repetidos ou atrasados.", "Não invente política de reembolso, taxa, prazo de repasse ou provedor de pagamento."),
    ("pedidos-restaurante", "Pedidos em restaurante", "Gera um prompt para arquitetar o fluxo digital de pedidos em restaurante. A pessoa pede por QR code na mesa, a cozinha recebe a comanda e o atendente pode corrigir um pedido antes de começar o preparo.", "Restaurante com pedido por QR code associado à mesa, comanda da cozinha e possibilidade de correção antes do preparo.", "Definir fluxo de pedido entre cliente, atendimento e cozinha com estado rastreável.", "Modele criação, confirmação, alteração, início do preparo e cancelamento. Defina a fonte de verdade da comanda e como impedir que duas versões conflitantes cheguem à cozinha.", "Não presumir integração com pagamento ou impressora; diferencie correção antes e depois do preparo."),
    ("biblioteca-digital", "Biblioteca digital", "Faça um prompt para desenhar arquitetura de uma biblioteca digital. Leitores podem pesquisar títulos, reservar um exemplar emprestado e acessar o livro quando a licença permitir.", "Biblioteca digital com catálogo pesquisável, reserva de exemplares emprestados e acesso condicionado à licença.", "Separar catálogo, disponibilidade, reservas e autorização de leitura.", "Descreva o ciclo de exemplar, fila de reserva, expiração, licenças e entrega do conteúdo. Compare armazenamento de catálogo e conteúdo protegido.", "Não invente prazos de empréstimo, DRM ou direitos de distribuição."),
    ("transporte-publico", "Planejador de transporte público", "Monta um prompt para arquitetar um planejador de viagens de ônibus e trem. A busca combina linhas programadas e avisos de interrupção publicados pelas operadoras.", "Planejador de viagens com horários programados e avisos de interrupção fornecidos por operadoras.", "Definir ingestão e consulta de horários e alterações sem confundir programação com atualização ao vivo.", "Mapeie formatos de operadores, normalização de linhas, busca de trajetos, cache e atualização de avisos. Explique como indicar a idade e a origem de cada dado.", "Não presumir cobertura geográfica, feeds em tempo real ou precisão dos dados do operador."),
    ("alertas-comunitarios", "Alertas comunitários", "Escreve um prompt para projetar um sistema de alertas de bairro sobre interrupção de água e energia. Os avisos precisam indicar origem e validade e podem ser enviados por moradores ou pela equipe local.", "Alertas de bairro sobre serviços, criados por moradores ou equipe local, com origem e validade visíveis.", "Definir publicação, verificação e expiração de avisos comunitários.", "Modele origem, revisão, região, prazo de validade, correção e histórico. Compare publicação imediata e moderação prévia conforme o risco de cada tipo de aviso.", "Não invente fonte oficial nem mostre aviso expirado como situação atual."),
    ("gestao-voluntariado", "Gestão de voluntariado", "Gera um prompt para arquitetura de uma plataforma de voluntariado. Organizações publicam turnos, pessoas se inscrevem e a equipe registra presença depois da atividade.", "Plataforma para organizações publicarem turnos, receberem inscrições e registrarem presença.", "Separar organização, oportunidade, inscrição, capacidade e registro de participação.", "Defina propriedade de dados por organização, limite de vagas, cancelamento, lista de espera e histórico de presença. Indique quais operações precisam de auditoria.", "Não invente verificação de identidade, certificação ou exigências de elegibilidade."),
    ("guia-museu", "Guia digital de museu", "Cria um prompt para desenhar um app de guia de museu. A pessoa pode baixar uma exposição antes da visita e abrir textos e áudios por número da obra mesmo sem sinal dentro do prédio.", "App de museu com pacotes de exposição baixáveis, conteúdo associado à obra e consulta offline.", "Definir publicação de exposições, pacote local e acesso resiliente no espaço do museu.", "Modele versão do pacote, download parcial, armazenamento local, áudio, atualização e remoção de exposição. Defina como identificar a obra sem depender de rede.", "Não presumir reconhecimento por câmera, Bluetooth ou localização interna."),
    ("agenda-veterinaria", "Agenda veterinária", "Faz um prompt para arquitetar uma agenda de clínica veterinária com profissionais, salas e tipos de consulta. A recepção precisa mover um horário sem perder o histórico da marcação anterior.", "Clínica veterinária com recursos compartilhados, agendamento e histórico de remarcação.", "Definir disponibilidade, reserva de recursos e trilha de alterações da agenda.", "Modele profissional, sala, duração, conflito de horário, remarcação e cancelamento. Compare agenda central e sincronização entre calendários se existir integração.", "Não invente regras clínicas, duração de consulta ou integração externa."),
    ("obra-campo", "Aplicativo de obra em campo", "Escreve um prompt para projetar a arquitetura de um app usado em canteiro de obras. A equipe registra inspeções e fotos em áreas sem sinal e envia as anotações quando voltar à conexão.", "App de obra com inspeções e fotos registradas offline e sincronizadas posteriormente.", "Definir captura local, anexos, identidade do registro e sincronização em conexão intermitente.", "Modele formulário de inspeção, arquivos, autoria, data local, fila de envio e confirmação remota. Descreva resolução de edição concorrente do mesmo registro.", "Não descartar notas locais; não inventar requisitos de segurança do canteiro ou retenção."),
    ("monitoramento-agricola", "Monitoramento agrícola", "Crie um prompt para desenhar a arquitetura de um painel agrícola que combina leituras de sensores de umidade e registros manuais de irrigação por talhão.", "Painel agrícola com leituras de sensores de umidade e registros manuais de irrigação organizados por talhão.", "Combinar séries temporais de sensores com eventos manuais preservando proveniência.", "Defina identidade do sensor, associação a talhão, unidade de medida, atraso, valores ausentes e consulta histórica. Separe observação do sensor de registro manual.", "Não invente precisão, frequência de leitura ou recomendação agronômica."),
    ("casa-inteligente", "Controle de casa inteligente", "Gera um prompt para arquitetar um app local de automação residencial. Cenas simples devem funcionar mesmo quando a internet externa cai, e a pessoa continua podendo controlar os dispositivos pela rede da casa.", "App residencial com cenas locais e controle na rede da casa durante indisponibilidade da internet.", "Separar controle local, integração de dispositivos e acesso remoto opcional.", "Mapeie hub local, protocolo existente, execução de cena, pareamento, credenciais e controle remoto. Compare dependência de nuvem com operação local para cada função.", "Não presumir marca, protocolo ou compatibilidade de dispositivos."),
    ("manutencao-equipamentos", "Manutenção de equipamentos", "Monta um prompt para desenhar um sistema de manutenção preventiva. Equipamentos têm calendário, ordens de serviço e peças usadas, e técnicos precisam atualizar o serviço pelo celular.", "Sistema de manutenção com equipamentos, calendário preventivo, ordens de serviço, peças e atualização móvel por técnicos.", "Definir domínio e fluxo entre plano, ordem, execução e estoque de peças.", "Modele equipamento, plano, ordem, transições, peças consumidas, anexos e auditoria. Considere atualização móvel com rede instável sem duplicar a baixa de peça.", "Não invente periodicidade de manutenção ou integração com ERP."),
    ("portal-documentos-escritorio", "Portal de documentos de escritório", "Cria um prompt para arquitetura de um portal interno de documentos com pastas por departamento, versões e aprovação antes da publicação geral.", "Portal interno com documentos por departamento, versões e fluxo de aprovação.", "Definir propriedade, autorização, versão e publicação controlada de documentos.", "Mapeie estados de rascunho, revisão, aprovação e publicação, histórico, busca e autorização herdada de pastas.", "Não presumir sistema de identidade ou regra de retenção; evite vazamento entre departamentos."),
    ("admissoes-universidade", "Portal de admissões", "Gera um prompt para projetar um portal de inscrição universitária. Candidatos salvam o formulário por etapas e a comissão analisa documentos sem alterar o que foi enviado.", "Portal de admissões com formulário em etapas, salvamento parcial e análise separada de documentos submetidos.", "Separar rascunho do candidato, submissão imutável e avaliação da comissão.", "Modele ciclo de inscrição, versões, anexos, permissões, pareceres e comunicação de pendências. Defina o que pode ser corrigido depois do envio.", "Não invente calendário acadêmico ou critérios de seleção."),
    ("recrutamento", "Sistema de recrutamento", "Faça um prompt para desenhar a arquitetura de um sistema de recrutamento. Vagas têm etapas configuráveis, candidatos podem se candidatar a mais de uma vaga e entrevistadores registram avaliações privadas.", "Sistema com vagas, etapas configuráveis, candidaturas múltiplas e avaliações privadas de entrevistadores.", "Definir relações entre candidato, vaga, candidatura, etapas e avaliação.", "Modele a candidatura independente da vaga, movimentação entre etapas, acesso às avaliações e trilha de auditoria.", "Não invente pontuação automática, integração com redes sociais ou política de retenção de currículos."),
    ("reembolso-despesas", "Reembolso de despesas", "Escreve um prompt de arquitetura para reembolso corporativo. Funcionários enviam comprovantes, gestores aprovam e o financeiro exporta pagamentos para um sistema existente.", "Fluxo de reembolso com comprovantes, aprovação gerencial e exportação para sistema financeiro existente.", "Separar submissão, aprovação, pagamento e integração financeira.", "Descreva estados, limites de edição, anexos, aprovação delegada, exportação e reconciliação do lote enviado.", "Não invente limites monetários ou API do sistema financeiro."),
    ("sinistro-seguros", "Abertura de sinistros", "Cria um prompt para arquitetar um portal de abertura de sinistros. A pessoa envia documentos em várias etapas e precisa acompanhar quais arquivos foram recebidos e quais ainda estão em análise.", "Portal de sinistros com envio incremental de documentos e estados visíveis de recebimento e análise.", "Modelar caso, documentos, revisão e histórico de estado.", "Defina upload parcial, identificação de documento, revisão, solicitação de complemento e acesso por papel. Separe estado do caso de estado de cada arquivo.", "Não invente decisão automatizada de cobertura ou regra legal."),
    ("cobranca-assinaturas", "Cobrança recorrente", "Monta um prompt para desenhar a arquitetura de cobrança recorrente de um serviço de assinatura. Planos podem mudar no meio do período, e o sistema precisa explicar cada cobrança na fatura.", "Serviço de assinatura com troca de plano durante o período e detalhamento da cobrança ao cliente.", "Definir ciclo de assinatura, alteração de plano, cálculo e explicação do valor cobrado.", "Modele período, evento de mudança, fatura, tentativa de cobrança e ajuste proporcional sem presumir política de preço. Compare provedor externo e ledger interno conforme o contrato.", "Não invente regras de proporcionalidade, impostos ou prazos de cobrança."),
    ("ingressos-assentos", "Ingressos com assentos", "Gera um prompt para projetar venda de ingressos com mapa de assentos. Um assento pode aparecer disponível para muitas pessoas, mas só uma compra pode confirmá-lo.", "Venda de ingressos com assentos exclusivos e alta concorrência durante abertura de vendas.", "Definir seleção temporária, exclusividade e confirmação de compra de assento.", "Modele disponibilidade, retenção temporária, expiração, pagamento, confirmação e liberação. Compare consistência e custo do caminho de compra.", "Não presumir tempo de retenção ou provedor; não confirmar dois pedidos para o mesmo assento."),
    ("roteiro-viagem", "Planejador de viagem compartilhado", "Faz um prompt para arquitetar um planejador de viagem em que várias pessoas editam o mesmo roteiro, anexando reservas e notas; cada participante pode ver quem alterou um item.", "Roteiro compartilhado com edição por várias pessoas, anexos e histórico de autoria por item.", "Definir colaboração, autorização e histórico do roteiro.", "Modele proprietário, participantes, permissões, itens, anexos, edição concorrente e trilha de alterações. Defina limites de compartilhamento de documentos privados.", "Não invente integração com companhias ou reserva automática."),
    ("solicitacoes-cidadao", "Solicitações de serviços públicos", "Crie um prompt para desenhar um app municipal de solicitação de reparo de iluminação. Moradores enviam localização e foto, acompanham protocolo e veem atualizações da equipe.", "App municipal para abrir e acompanhar solicitações geolocalizadas com fotos e atualizações de equipe.", "Definir entrada do pedido, roteamento operacional e acompanhamento público.", "Modele protocolo, área responsável, evidências, status, comunicação e agregação pública. Avalie minimização de dados pessoais na visualização aberta.", "Não invente prazo de atendimento nem publique dados pessoais do solicitante."),
    ("aprendizagem-idiomas", "Aprendizagem de idiomas", "Gera um prompt para projetar um app de prática de idiomas. As lições baixadas devem funcionar no avião e o progresso deve ser reconciliado ao usar dois dispositivos.", "App de lições de idioma com conteúdo baixado offline e progresso sincronizado entre dois dispositivos.", "Separar pacote de lição, progresso local e progresso sincronizado.", "Modele versão do conteúdo, estado da lição, progresso por usuário e conflito entre sessões. Defina como sincronizar tentativas sem duplicar pontos.", "Não invente método pedagógico, pontuação ou serviço de voz."),
    ("streaming-audio", "Streaming de áudio", "Escreve um prompt para arquitetura de streaming de áudio com playlists pessoais, reprodução contínua e download autorizado para ouvir sem rede.", "Serviço de áudio com playlists pessoais, reprodução contínua e downloads offline autorizados.", "Definir catálogo, entrega de mídia, fila de reprodução e acesso offline licenciado.", "Separe metadados, segmentos de áudio, reprodução, cache local, autorização e expiração de download. Compare entrega progressiva e adaptativa conforme formatos disponíveis.", "Não invente catálogo, formatos, licenças ou provedor de CDN."),
    ("gestao-ativos-digitais", "Gestão de ativos digitais", "Monta um prompt para desenhar um repositório de imagens e vídeos de uma equipe de marketing. Os arquivos têm versões aprovadas, tags e restrições de uso por campanha.", "Repositório de mídia com versões aprovadas, tags e restrições de uso associadas a campanhas.", "Modelar ativos, versões, aprovação, busca e direitos de uso.", "Defina metadados, derivações, indexação, aprovação e vínculo de permissão com campanha. Explique a origem da versão publicada.", "Não presumir reconhecimento de conteúdo ou prazo legal; impeça reutilização de ativo com uso expirado se a regra for fornecida."),
    ("app-desktop-projetos", "Aplicativo desktop de projetos", "Crie um prompt para projetar um app desktop de desenho técnico que guarda projetos grandes localmente e exporta arquivos para um formato aberto. Não precisa colaborar pela internet.", "App desktop para desenho técnico, projetos grandes locais e exportação em formato aberto; sem colaboração online.", "Definir estrutura local, processamento de projeto e intercâmbio por formato aberto.", "Analise modelo de documento, salvamento incremental, recuperação após falha, importação/exportação e compatibilidade entre versões.", "Não invente sistema operacional, extensão ou tamanho máximo de arquivo."),
    ("extensao-navegador", "Extensão de navegador", "Faz um prompt para arquitetar uma extensão de navegador que organiza abas por projeto e sincroniza grupos entre computadores do mesmo usuário.", "Extensão de navegador com grupos de abas por projeto e sincronização entre computadores autenticados.", "Definir limites entre extensão, armazenamento local e serviço opcional de sincronização.", "Mapeie permissões do navegador, ciclo de vida das abas, persistência local, conflito entre dispositivos e protocolo de sync.", "Não pedir permissões amplas sem justificativa nem presumir navegador ou provedor de sync."),
    ("pdv-offline", "Ponto de venda offline", "Gera um prompt para projetar um ponto de venda que registra vendas em uma loja mesmo sem internet e sincroniza quando voltar. O caixa precisa fechar o turno sem duplicar vendas.", "PDV em loja com registro local offline, sincronização posterior e fechamento de turno sem duplicidade.", "Definir ledger local, identificadores de venda e reconciliação com servidor.", "Modele sequência local, impressão se já existir, sincronização idempotente, estoque, fechamento e conflito de preço.", "Não invente regra fiscal, dispositivo, forma de pagamento offline ou autoridade final sobre preço."),
    ("leitura-codigo-barras", "Leitura de código de barras", "Escreve um prompt para desenhar a arquitetura de um app de inventário que usa câmera para ler etiquetas e atualiza contagem por localização física.", "App de inventário com leitura de etiqueta pela câmera e contagem associada a endereço físico do depósito.", "Definir captura, resolução de identificador e lançamento rastreável da contagem.", "Mapeie entrada da câmera, validação do código, busca de item, sessão de contagem, sincronização e tratamento de leitura repetida.", "Não assumir modelo de câmera ou formato de etiqueta; evite somar a mesma leitura repetida sem confirmação."),
    ("importacao-parceiros", "Importação de dados de parceiros", "Cria um prompt para arquitetura de importação de planilhas de parceiros. Arquivos podem ter cabeçalhos diferentes e o operador precisa revisar erros antes de confirmar a carga.", "Importação de planilhas com formatos variados, validação e revisão humana antes da confirmação.", "Separar recebimento, interpretação, validação, revisão e commit dos dados importados.", "Modele mapeamento de colunas, prévia, erros por linha, correção e aplicação atômica ou por lote. Preserve o arquivo de origem com acesso controlado.", "Não presumir esquema de parceiros ou aceitar carga parcial silenciosa."),
    ("entrega-webhooks", "Entrega de webhooks", "Faz um prompt para desenhar um serviço que envia webhooks aos clientes. Destinatários podem ficar indisponíveis e cada cliente precisa consultar tentativas anteriores.", "Serviço emissor de webhooks com destinatários externos instáveis e histórico de tentativas consultável pelo cliente.", "Definir entrega, repetição, assinatura e visibilidade de falha.", "Modele evento, endpoint cadastrado, assinatura, limite de tentativas, backoff, reenvio manual e retenção de histórico.", "Não garantir entrega exatamente uma vez; não expor payload de outro cliente."),
    ("motor-workflow", "Motor de workflow", "Gera um prompt para arquitetar um motor de workflow usado por equipes para aprovar documentos. Cada organização pode configurar etapas, responsáveis e condições simples.", "Workflow de aprovação de documentos configurável por organização, com etapas, responsáveis e condições.", "Definir modelo de workflow versionado e execução rastreável.", "Separe definição de workflow, instância em andamento, tarefa e decisão. Considere publicação de nova versão enquanto instâncias antigas continuam ativas.", "Não criar uma linguagem de scripts geral nem inventar controles de conformidade."),
    ("motor-regras", "Motor de regras", "Monta um prompt para decidir se regras de elegibilidade devem ficar em código ou em uma configuração editável por analistas. As regras atuais são pequenas, mas mudam mensalmente e precisam de histórico.", "Regras pequenas de elegibilidade mudam mensalmente, são editadas por analistas e precisam de histórico.", "Comparar configuração versionada com regras embutidas em código.", "Avalie validação, autoria, publicação, teste de regras, rollback, avaliação determinística e auditoria. Defina fronteira para evitar uma DSL desnecessária.", "Não presumir que analistas precisam escrever código ou que toda mudança exige deploy."),
    ("trilha-auditoria", "Trilha de auditoria", "Crie um prompt para desenhar uma trilha de auditoria para alterações de permissões. Administradores precisam saber quem mudou o quê, quando e qual valor foi substituído.", "Alterações administrativas de permissões devem registrar autor, momento, operação e valores anterior e novo.", "Definir registro de auditoria confiável, consultável e protegido contra alteração comum.", "Mapeie eventos auditáveis, identidade do ator, recurso, valores mascarados, integridade, consulta e retenção.", "Não registrar segredos ou dados excessivos; não tratar log técnico como prova inviolável sem controle correspondente."),
    ("rollout-gradual", "Liberação gradual de funcionalidades", "Faz um prompt para projetar liberação gradual de uma nova busca. A equipe quer ativar por grupo de usuários, observar erros e voltar à versão anterior sem novo deploy.", "Nova busca precisa de ativação por grupos, observação de erro e reversão sem novo deploy.", "Definir controle de rollout, avaliação por usuário e reversão operacional.", "Modele fonte de configuração, consistência, segmentação, cache, fallback e auditoria. Separe flag temporária de configuração permanente.", "Não presumir ferramenta específica nem permitir regra de segmentação que exponha dados pessoais."),
    ("medicao-uso-cobranca", "Medição de uso", "Gera um prompt para arquitetura de cobrança por uso de uma plataforma de renderização. O cliente vê consumo diário e a fatura mensal precisa corresponder aos eventos contabilizados.", "Plataforma de renderização com medição diária por cliente e cobrança mensal consistente com eventos de uso.", "Projetar ingestão, agregação e reconciliação de unidades faturáveis.", "Defina evento idempotente, relógio e período, agregação, correção tardia, prévia de consumo e fechamento de fatura.", "Não invente unidade de cobrança, preço ou tolerância de atraso."),
    ("recuperacao-conta", "Recuperação de conta", "Escreve um prompt para desenhar recuperação de conta para um serviço com login por link enviado por email. O link expira, pode ser solicitado várias vezes e não deve permitir reutilização.", "Serviço com autenticação por link de email, expiração, múltiplas solicitações e uso único.", "Definir emissão, invalidação e consumo seguro de tokens de recuperação.", "Modele entropia e armazenamento do token conforme práticas existentes, expiração, revogação, concorrência e notificação da alteração.", "Não invente provedor de email ou prazo de expiração; não registrar token em logs."),
    ("rotacao-segredos", "Rotação de chaves", "Monta um prompt para planejar rotação de chaves usadas para cifrar arquivos armazenados. Arquivos antigos precisam continuar legíveis durante a migração e uma falha não pode perder a chave atual.", "Arquivos cifrados com chaves rotacionáveis; legado precisa continuar legível durante migração sem perda de chave.", "Definir ciclo de chave, leitura compatível e reprocessamento seguro.", "Mapeie identificador de versão da chave, envelope ou metadado existente, acesso a KMS se houver, rotação, re-encriptação e rollback.", "Não mostrar material secreto nem assumir provedor; manter plano para falha parcial e recuperação."),
    ("retencao-expurgo", "Retenção e expurgo de dados", "Cria um prompt para projetar retenção e expurgo de dados de atividade. O usuário pode exportar sua conta, mas registros agregados precisam continuar disponíveis sem identificar a pessoa.", "Serviço com exportação de conta, expurgo de dados identificáveis e retenção de agregados anonimizados.", "Mapear ciclo de vida, cópias e separação entre identificadores e agregados.", "Identifique origens, réplicas, backups, logs, exportação, exclusão e método de anonimização verificável.", "Não invente prazo legal nem chame pseudonimização de anonimização sem analisar reidentificação."),
    ("workspace-cifrado-cliente", "Workspace cifrado no cliente", "Gera um prompt para arquitetar um workspace de arquivos cifrados no dispositivo antes do upload. O servidor pode guardar blobs e metadados mínimos, mas não deve precisar do conteúdo aberto.", "Workspace com cifragem no dispositivo, blobs remotos e metadados mínimos; servidor não deve processar conteúdo aberto.", "Definir envelope de chaves, metadados permitidos, compartilhamento e recuperação.", "Analise geração e armazenamento de chaves, versionamento, compartilhamento autorizado, busca limitada e compatibilidade entre dispositivos.", "Não invente algoritmo ou promessa de segurança; identifique consequências de perder a chave e limites de busca cifrada."),
    ("versionamento-schema-cliente", "Evolução de esquema com clientes antigos", "Faça um prompt para projetar evolução de dados em um app instalado em dispositivos que podem ficar meses sem atualizar. O servidor precisa continuar aceitando clientes antigos durante uma migração gradual.", "App móvel com clientes offline por longos períodos e migração gradual mantendo compatibilidade de protocolo.", "Definir compatibilidade entre versões do cliente, API e armazenamento.", "Mapeie versões, campos opcionais, capacidade de negociação, migrações de leitura e escrita e critérios para retirar suporte.", "Não presumir atualização forçada; preserve dados criados em versão antiga."),
    ("data-mesh-analitico", "Data mesh analítico", "Escreve um prompt para avaliar uma organização em que três áreas publicam conjuntos de dados para análise. Cada área define seu domínio, mas métricas comuns precisam ter significado consistente.", "Três áreas publicam dados analíticos próprios, com métricas comuns que precisam manter semântica coerente.", "Avaliar domínios de dados, contratos e governança federada.", "Defina propriedade, catálogo, contrato, qualidade, acesso e semântica compartilhada. Compare abordagem federada com plataforma centralizada.", "Não escolher arquitetura por nome; não presumir maturidade ou ferramentas existentes."),
    ("edge-processamento", "Processamento na borda", "Cria um prompt para desenhar processamento de imagens perto das lojas para reduzir envio de arquivos grandes pela rede. A conexão pode ser intermitente e os resultados precisam chegar ao serviço central depois.", "Lojas processam imagens localmente para reduzir tráfego; conexão intermitente; resultados devem sincronizar com serviço central.", "Definir execução local, atualização de modelos e envio confiável de resultados.", "Mapeie dispositivo de borda, processamento, armazenamento temporário, sincronização, telemetria e atualização remota.", "Não invente hardware, tamanho de modelo ou garantia de conectividade; considere como retirar dados locais após confirmação."),
    ("cache-midia-global", "Entrega global de imagens", "Gera um prompt para arquitetura de entrega de imagens de uma coleção pública usada por pessoas em várias regiões. Algumas imagens são substituídas mantendo a mesma URL e a atualização precisa se propagar.", "Coleção pública de imagens acessada em múltiplas regiões, com substituição de conteúdo preservando URL.", "Definir versionamento, cache e propagação de substituições.", "Compare URL imutável com versionamento, invalidação, origem e derivação de formato. Descreva o risco de cache antigo durante atualização.", "Não invente tráfego global ou provedor; não expor imagens privadas em cache público."),
    ("streaming-video-aula", "Streaming de aulas gravadas", "Monta um prompt para desenhar entrega de vídeo de aulas gravadas com legendas e retomada de posição. O curso pode trocar um vídeo sem alterar o identificador da aula.", "Aulas gravadas com legendas e retomada; vídeo pode ser substituído mantendo identificador da aula.", "Separar entidade da aula, versão da mídia e entrega adaptativa.", "Modele transcodificação, manifestos, legendas, miniaturas, versão do ativo e posição de reprodução do aluno.", "Não invente codecs ou provedores; preserve progresso quando mídia de uma aula for substituída."),
    ("atualizacao-firmware", "Atualização de firmware", "Crie um prompt para arquitetura de atualização de firmware de sensores instalados em locais remotos. Alguns dispositivos ficam offline por dias e precisam voltar à versão funcional se a atualização falhar.", "Sensores remotos recebem firmware com conectividade intermitente e precisam de reversão após falha.", "Definir distribuição em lotes, confirmação de instalação e rollback do dispositivo.", "Mapeie assinatura e versão do pacote, elegibilidade, janela de contato, estado de instalação, relatório e recuperação local.", "Não invente hardware ou protocolo; não aplicar atualização incompatível em todos os dispositivos de uma vez."),
    ("telemetria-frota", "Telemetria de frota", "Gere um prompt para desenhar ingestão de telemetria de veículos. Cada veículo envia posição e leitura de sensores em intervalos diferentes, podendo armazenar dados e reenviá-los depois.", "Veículos enviam séries de localização e sensores em frequências diferentes, com buffer e reenvio após desconexão.", "Definir ingestão ordenável, identidade de dispositivo e consultas históricas.", "Modele timestamp do dispositivo, chegada tardia, deduplicação, retenção e particionamento por veículo ou período.", "Não invente taxa de amostragem, precisão ou prazo de retenção; proteja localização individual."),
    ("navegacao-trilha-offline", "Navegação em trilhas offline", "Faz um prompt para arquitetura de um app de trilhas que baixa mapas e rotas antes da viagem. Durante a caminhada, o dispositivo pode ficar sem sinal e precisa registrar o percurso localmente.", "App de trilhas com mapas e rotas baixados antes, navegação sem rede e gravação local do percurso.", "Definir pacotes offline, coordenadas, registro local e atualização de mapas.", "Separe dados base de mapa, rotas, posição atual e trilha gravada. Modele versão do pacote, espaço disponível, permissões e exportação posterior.", "Não presumir provedor de mapas ou localização contínua em segundo plano; explicite consumo de bateria e privacidade."),
    ("multi-regiao-workflow", "Distribuição multirregional", "Escreve um prompt para desenhar distribuição de um serviço de documentos em duas regiões. A equipe precisa decidir onde gravações são aceitas e como evitar conflitos quando as regiões perdem comunicação.", "Serviço de documentos em duas regiões com decisão necessária sobre escrita e comportamento em partição de rede.", "Comparar consistência, disponibilidade e operação multirregional.", "Analise topologia ativa/passiva ou ativa/ativa, roteamento, replicação, conflito, failover e recuperação de região.", "Não invente requisito de residência ou latência; exponha consequências de aceitar ou bloquear escrita durante partição."),
    ("restauracao-backup", "Restauração de backup", "Cria um prompt para arquitetura de backup de um sistema de documentos. A equipe já faz cópias diárias, mas nunca testou restaurar uma coleção grande nem sabe quanto tempo a recuperação levaria.", "Sistema de documentos com backups diários não testados e tempo de recuperação desconhecido.", "Projetar estratégia de backup e teste de restauração mensurável.", "Mapeie consistência, retenção, cópia isolada, criptografia, restauração parcial e validação de integridade. Defina um exercício controlado para medir recuperação.", "Não afirmar RPO/RTO sem medir; não substituir backups atuais sem validar recuperação."),
    ("recomendacao-conteudo", "Recomendação de conteúdo", "Monta um prompt para projetar recomendações de artigos em um portal. A primeira versão pode usar regras explícitas e precisa explicar quais sinais influenciaram a lista; não há dataset de treinamento disponível.", "Portal de artigos sem dataset de treino; versão inicial baseada em regras explícitas e explicação dos sinais usados.", "Comparar regras, busca e personalização sem presumir machine learning.", "Defina eventos permitidos, perfil, explicabilidade, atualização, fallback e avaliação da qualidade com dados disponíveis.", "Não inventar dataset, perfil sensível ou ganho de engajamento; manter lista útil sem personalização."),
]

ASK_EXAMPLES = [
    ("ASK-101", "Projeta a arquitetura desse produto.", "Qual é o produto e que resultado ele precisa oferecer? Se o sistema já existe, a outra IA terá acesso ao repositório ou a algum diagrama?"),
    ("ASK-102", "Qual banco eu uso para guardar os dados dos sensores?", "Que tipo de leitura os sensores enviam, com que frequência e quais consultas precisam ser feitas? Essas respostas mudam a escolha do armazenamento."),
    ("ASK-103", "Quero colocar tudo em microserviços.", "Qual problema você espera resolver com a separação e como o sistema está organizado hoje? A IA poderá inspecionar o projeto para avaliar as fronteiras atuais?"),
    ("ASK-104", "Faz uma arquitetura na nuvem.", "Qual sistema precisa ser implantado e onde ele roda hoje? Há restrições de provedor, parada, localidade dos dados ou operação que a arquitetura deve respeitar?"),
    ("ASK-105", "Deixa o backend escalável.", "Que operação está chegando ao limite e qual evidência você tem, como volume, tempo de resposta ou erros? Sem isso, o prompt poderia escolher um gargalo que não existe."),
    ("ASK-106", "Arquitetura segura para uma plataforma.", "Que plataforma ou fluxo você quer proteger e quais materiais a outra IA poderá analisar? Assim o prompt delimita a análise sem inventar ativos ou serviços."),
    ("ASK-107", "Desenha a API para o app.", "Quais ações o app precisa fazer e quem consome essa API além dele? Há contrato ou serviço existente que precisa continuar compatível?"),
    ("ASK-108", "Escolhe a tecnologia do meu aplicativo.", "Para qual plataforma o app será feito e qual problema principal ele resolve? A decisão será para um projeto novo ou para continuar um repositório existente?"),
]

PROCEED_EXAMPLES = [
    ("GO-101", "Crie um prompt para projetar um guia digital de museu. O prédio tem sinal ruim, então a pessoa baixa a exposição em casa e consulta texto e áudio por número da obra durante a visita.", "Museu precisa de conteúdo de exposição baixado antes da visita e consulta local por identificador da obra.", "Definir publicação de exposições, pacote offline e acesso local confiável.", "Inspecione os sistemas de conteúdo disponíveis, modele versão do pacote, download parcial, armazenamento, áudio e remoção. Inclua como identificar a obra sem rede e como avisar que existe versão nova."),
    ("GO-102", "Faz um prompt para arquitetar pedidos digitais de restaurante. A pessoa pede pelo QR code da mesa, a cozinha recebe a comanda e alterações só podem ser feitas antes de iniciar o preparo.", "Restaurante com pedido ligado à mesa, comanda de cozinha e alteração permitida antes do preparo.", "Definir fluxo de estado e responsabilidades entre pedido, atendimento e cozinha.", "Modele criação, confirmação, alteração, início de preparo e cancelamento. Explique a fonte de verdade e como evitar que uma comanda antiga substitua a atual. Não inclua pagamento se não for necessário."),
    ("GO-103", "Monta um prompt para projetar ingestão de dados de sensores agrícolas. Os sensores podem ficar sem conexão e reenviar leituras antigas. Cada leitura precisa manter horário e identificação do talhão.", "Sensores agrícolas com conexão intermitente reenviam medições tardias; leituras precisam preservar horário e talhão.", "Desenhar ingestão idempotente e consulta de séries temporais com origem rastreável.", "Defina identidade, timestamp de origem, timestamp de recebimento, deduplicação, ordenação e vínculo com talhão. Compare armazenamento conforme consultas históricas, sem inventar frequência ou precisão."),
    ("GO-104", "Escreve um prompt para uma plataforma de voluntariado. Organizações publicam turnos, voluntários se inscrevem, a vaga não pode exceder a capacidade e o responsável registra presença.", "Plataforma com organizações, turnos com capacidade limitada, inscrições e registro de presença.", "Modelar propriedade organizacional e ciclo de inscrição sem exceder vagas.", "Defina entidade de turno, capacidade, concorrência de inscrições, cancelamento, lista de espera se necessária e registro de presença. Identifique quais decisões precisam de regra da organização."),
    ("GO-105", "Gera um prompt para desenhar atualização de firmware de sensores. Os dispositivos usam rede intermitente, devem receber atualizações em lotes e precisam retornar à versão funcional se a instalação falhar.", "Sensores remotos com conectividade intermitente, atualização gradual em lotes e rollback após falha.", "Projetar distribuição, validação e recuperação de firmware.", "Mapeie pacote assinado, compatibilidade, elegibilidade, estado local, confirmação, telemetria e reversão. Diferencie interrupção durante download e falha após instalação. Não escolha fabricante ou protocolo sem evidência."),
    ("GO-106", "Cria um prompt para arquitetura de dados de reembolso. Funcionários enviam recibos, gestores aprovam e o financeiro exporta pagamentos. Um envio repetido do mesmo lote não pode pagar duas vezes.", "Fluxo de despesas com recibos, aprovação e exportação financeira sujeita a repetição de lote.", "Definir idempotência entre aprovação, exportação e confirmação do pagamento.", "Modele identificador do lote, estado da exportação, confirmação, reconciliação e trilha de auditoria. Separe aprovação interna de pagamento efetivamente confirmado pelo sistema financeiro."),
    ("GO-107", "Faz um prompt para projetar uma biblioteca digital. Reservas são feitas em fila; quando um exemplar fica disponível, a próxima pessoa recebe prazo para acessar e a fila precisa continuar correta após falha de notificação.", "Biblioteca digital com fila de reserva, disponibilidade temporária para a próxima pessoa e notificação sujeita a falha.", "Separar ordem da fila, concessão temporária e canal de aviso.", "Defina transição de exemplar, posição na fila, expiração, entrega do conteúdo e retentativa de notificação. A disponibilidade não pode depender exclusivamente da entrega do aviso."),
    ("GO-108", "Escreve um prompt para planejar restauração de documentos a partir de backup. O serviço está em produção, tem cópias diárias, mas a equipe não testou restauração parcial e precisa medir quanto demora recuperar um conjunto escolhido.", "Serviço ativo com backups diários não testados; recuperação parcial de um conjunto específico precisa ser medida.", "Desenhar e validar recuperação seletiva sem comprometer os dados atuais.", "Mapeie consistência, índices, dependências, integridade e destino isolado da restauração. Proponha exercício seguro e medição real, sem declarar metas de recuperação antes do teste."),
]

def slugify(text):
    value = unicodedata.normalize("NFKD", text.lower())
    value = "".join(char for char in value if not unicodedata.combining(char))
    return re.sub(r"[^a-z0-9]+", "-", value).strip("-")


def architecture_prompt(context, objective, focus):
    return f"""Você é responsável por analisar e propor uma arquitetura de software adequada ao contexto confirmado. Entregue uma proposta fundamentada, não uma escolha por moda. Não implemente código, a menos que isso seja pedido explicitamente.

CONTEXTO RELEVANTE
{context}

OBJETIVO DA ANÁLISE
{objective}

FOCO ARQUITETURAL DESTA SOLICITAÇÃO
{focus}

MÉTODO DE ANÁLISE

1. Separe requisitos explícitos, fatos observados, hipóteses e decisões ainda abertas. Não acrescente país, escala, equipe, orçamento, provedor, regulação ou ferramenta que não tenha sido informada ou observada.
2. Se o repositório, diagramas, contratos ou documentação estiverem disponíveis, inspecione os materiais relevantes antes de recomendar mudanças. Se não estiverem acessíveis, diga o que falta e formule a análise com base apenas no contexto confirmado.
3. Desenhe os componentes necessários, a responsabilidade de cada um, as fronteiras de domínio e os fluxos de dados e chamadas. Indique onde ficam estado, persistência, identidade e integrações quando forem pertinentes a este caso.
4. Analise especificamente o foco indicado acima. Verifique os atributos de qualidade que realmente importam aqui, como segurança, privacidade, consistência, disponibilidade, latência, custo operacional e facilidade de evolução.
5. Compare no máximo três alternativas plausíveis. Para cada uma, explique benefícios, limitações, dependências, custo de operação e condição em que seria adequada. Não apresente uma tecnologia como requisito sem evidência.
6. Percorra falhas e recuperação relevantes: dependência indisponível, repetição, dados antigos, migração, concorrência ou perda de conexão, conforme o cenário. Mostre como cada falha aparece para quem usa o sistema.
7. Recomende uma opção proporcional ao contexto. Apresente etapas incrementais e reversíveis quando houver sistema existente. Identifique riscos, decisões bloqueadoras e perguntas que continuam abertas.

ENTREGÁVEIS

Apresente um resumo da recomendação, requisitos e premissas, mapa de componentes e responsabilidades, principais fluxos de dados, alternativas comparadas e trade-offs, riscos e estratégia de evolução. Use um diagrama apenas se ele esclarecer as fronteiras ou os fluxos. Diferencie decisão fundamentada de hipótese e não invente números de desempenho ou custo.

LIMITES

- Não escolha monólito, microsserviços, banco, nuvem ou framework sem relacionar a escolha aos requisitos e materiais observados.
- Não transforme uma proposta em implementação nem altere arquivos sem autorização explícita.
- Não trate falta de informação como motivo para inventar. Pergunte somente se a resposta puder mudar materialmente a recomendação; se não bloquear, apresente a lacuna como decisão aberta e continue com alternativas.
- Não repita nem cite literalmente o pedido do usuário dentro da proposta. Use apenas a síntese e os requisitos confirmados desta instrução.
- Não alegue que inspecionou código, executou testes ou mediu algo sem ter feito isso.

Ao final, registre limitações da análise, evidências usadas e perguntas que precisam de resposta antes da implementação."""


def final_message(prompt):
    return f"Segue o prompt:\n{FENCE}text\n{prompt}\n{FENCE}"


def make_topic_record(index, topic):
    slug, title, request, context, objective, focus, risk = topic
    focus = f"{focus} Risco específico a esclarecer: {risk}"
    prompt = architecture_prompt(context, objective, focus)
    return {
        "id": f"ARQ-{index:03d}",
        "category": "arquitetura",
        "topic": title,
        "messages": [
            {"role": "user", "content": request},
            {"role": "assistant", "content": final_message(prompt)},
        ],
    }


def make_ask_records():
    return [{
        "id": identifier,
        "category": "pedir_contexto",
        "messages": [
            {"role": "user", "content": request},
            {"role": "assistant", "content": question},
        ],
    } for identifier, request, question in ASK_EXAMPLES]


def make_proceed_records():
    rows = []
    for identifier, request, context, objective, focus in PROCEED_EXAMPLES:
        prompt = architecture_prompt(context, objective, focus)
        rows.append({
            "id": identifier,
            "category": "seguir_com_contexto",
            "messages": [
                {"role": "user", "content": request},
                {"role": "assistant", "content": final_message(prompt)},
            ],
        })
    return rows


def validate_record(row):
    messages = row["messages"]
    if not messages or any(m["role"] not in {"user", "assistant"} for m in messages):
        raise ValueError(f"Mensagens inválidas: {row['id']}")
    assistant = [m["content"] for m in messages if m["role"] == "assistant"]
    final = next((text for text in reversed(assistant) if FENCE in text), None)
    for message in messages:
        text = message["content"]
        if "\ufffd" in text or "⚙" in text or "FERROTES" in text or "MÉTODO DE TRABAJO" in text or "architecure" in text:
            raise ValueError(f"Texto corrompido ou idioma misturado: {row['id']}")
    if final is not None:
        if final.count(FENCE) != 2 or not final.startswith(f"Segue o prompt:\n{FENCE}text\n") or not final.endswith(f"\n{FENCE}"):
            raise ValueError(f"Bloco ou encerramento inválido: {row['id']}")
        first_user = next(m["content"] for m in messages if m["role"] == "user")
        if first_user in final:
            raise ValueError(f"Pedido do usuário copiado literalmente: {row['id']}")
        lines = [line.strip() for line in final.splitlines() if line.strip()]
        duplicated = [line for line, count in Counter(lines).items() if count > 1]
        if duplicated:
            raise ValueError(f"Linhas repetidas em {row['id']}: {duplicated[:2]}")
    return final is not None


def write_jsonl(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            validate_record(row)
            handle.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n")


def build():
    if len(TOPICS) != 50 or len({item[0] for item in TOPICS}) != 50:
        raise ValueError("A lista precisa conter exatamente 50 tópicos únicos de arquitetura.")
    OUTPUT.mkdir(parents=True, exist_ok=True)
    # Remove somente os antigos JSONL de treinamento desta pasta; documentos e configurações permanecem.
    for old in OUTPUT.glob("*.jsonl"):
        old.unlink()
    for index, topic in enumerate(TOPICS, 1):
        slug, title = topic[0], topic[1]
        row = make_topic_record(index, topic)
        write_jsonl(OUTPUT / f"ARQ-{index:03d}-{slug}.jsonl", [row])
    ask_rows = make_ask_records()
    proceed_rows = make_proceed_records()
    write_jsonl(OUTPUT / "DEC-001-pedir-contexto.jsonl", ask_rows)
    write_jsonl(OUTPUT / "DEC-002-seguir-sem-recusa.jsonl", proceed_rows)
    BASE_PROMPT_PATH = ROOT / "gerador" / "PROMPT_BASE.txt"
    BASE_PROMPT_PATH.write_text(BASE_PROMPT + "\n", encoding="utf-8")
    total_records = 50 + len(ask_rows) + len(proceed_rows)
    manifest = {
        "format": "jsonl-chat-messages-v1",
        "training_files": 52,
        "architecture_files": 50,
        "decision_files": 2,
        "conversation_records": total_records,
        "architecture_records": 50,
        "ask_for_context_records": len(ask_rows),
        "proceed_with_context_records": len(proceed_rows),
        "source_globs": ["treinamento/exemplos/ARQ-*.jsonl", "treinamento/exemplos/DEC-*.jsonl"],
        "notes": [
            "O pedido original é usado para entender a intenção e não é copiado literalmente para o prompt final.",
            "As conversas DEC-001 ensinam a fazer perguntas quando contexto essencial falta.",
            "As conversas DEC-002 ensinam a gerar o prompt quando já há base suficiente, sem recusa desnecessária.",
            "Cada resposta final termina imediatamente após um único bloco de código.",
            "O prompt-base e os documentos não são exemplos do conjunto de treinamento.",
        ],
    }
    (ROOT / "treinamento" / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Gerados 50 arquivos de arquitetura e 2 arquivos de decisão, com {total_records} conversas.")


if __name__ == "__main__":
    build()
