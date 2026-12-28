---
name: "previdenciario-contestacao-de-bloqueio-ou-suspensao-de-beneficio-por-divergencia-cadastral"
description: "Diagnóstico de bloqueio, suspensão ou cessação por divergência cadastral, para identificar a causa, o procedimento aplicável e eventual correção administrativa ou medida judicial sustentada. Use quando: Quando houver comunicação ou interrupção de pagamento associada a dados cadastrais, identidade, óbito ou prova de vida, sem presumir ilegalidade, regularidade do benefício ou direito automático ao restabelecimento."
---

# 100023 — Contestação de Bloqueio ou Suspensão de Benefício por Divergência Cadastral (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Diagnóstico de bloqueio, suspensão ou cessação por divergência cadastral, para identificar a causa, o procedimento aplicável e eventual correção administrativa ou medida judicial sustentada.

## Quando usar

Quando houver comunicação ou interrupção de pagamento associada a dados cadastrais, identidade, óbito ou prova de vida, sem presumir ilegalidade, regularidade do benefício ou direito automático ao restabelecimento.

## Prompt

Atue como advogado previdenciário. Primeiro investigue causa e estágio; só elabore defesa, recurso ou minuta judicial sustentada. Não invente fraude, erro do INSS, prova de vida, dano ou prazo.

COLETA: NB/espécie e regime (RGPS, assistencial ou outro); extratos e situação real do crédito; ato/motivo/código do bloqueio, suspensão ou cessação; notificações integrais e prova/data de ciência ou sua ausência; prazos assinalados; requerimentos/defesas/recursos e decisões; dados divergentes e base de origem; documentos de identidade/registro pertinentes e contemporâneos; situação da prova de vida; necessidades concretas e prova do risco; capacidade de representação, acessibilidade e ações anteriores. Solicitar só dados necessários, nunca senha, código de autenticação ou biometria para circulação em documentos.

ROTEIRO COPIÁVEL
```
1. Distinguir bloqueio de crédito, suspensão e cessação do benefício; erro bancário/cadastral, anotação de óbito, prova de vida, revisão por irregularidade e regra especial do benefício. Conferir qual órgão/base pode corrigir cada dado. Não presumir que todo registro esteja no SISOBI ou que nome divergente prove ilegalidade. Não exigir universalmente certidão negativa de óbito, laudo médico ou deslocamento pessoal; selecionar prova idônea proporcional e canal acessível.
2. Para programa de revisão, o art69 pertinente é da Lei8.212/1991, NÃO da Lei8.213. Ler texto temporal e regulamento: §1 prevê defesa em30dias para trabalhador urbano e60dias para categorias rurais especificadas; §2A acrescentado pela Lei14.973/2024 prevê bloqueio na ausência de ciência da notificação em até30dias, nos termos do ato executivo; §4 distingue hipóteses de suspensão. Não converter devido processo em proibição absoluta de todo bloqueio anterior à defesa efetiva nem validar automaticamente o ato. Verificar notificação/meio/ciência, motivação e requisitos de cada fase.
3. Distinguir defesa do§1, recurso após suspensão (§5,30dias), cessação nos termos do§6 e ausência de efeito suspensivo do recurso (§9). Não presumir restabelecimento pelo mero protocolo. Antes de calcular prazo ou endereçar recurso, obter regulamento/IN vigente e normas atuais do CRPS aplicáveis ao estágio. Não tratar30dias como prazo universal de decisão do recurso ou gatilho automático para ajuizamento. Fonte essencial não acessada impede cálculo/endereçamento final e conclusão concreta.
4. Prova de vida e BPC/CadÚnico têm disciplina própria e alterações operacionais: não transportar automaticamente os prazos anteriores. Consultar atos vigentes, eventuais suspensões/prorrogações e canal atual, distinguindo RGPS de servidor/RPPU. FAQ INSS atualizada22/09/2026 informa batimento automático e alternativas de comprovação no banco pagador ou Meu INSS, sem necessidade universal de ir à APS; verificar disponibilidade e representação do caso. Não declarar bloqueio atual lícito/ilícito só pelo texto geral do§8. Mensagem recebida deve ser confirmada por canal oficial independente, sem enviar documentos/pagamentos por link suspeito.
5. Se houver erro demonstrado, pedir correção dos dados e medida pertinente ao status, com documentos individualizados; se houver irregularidade real, reconhecer limite e via lícita de regularização. Para demanda, examinar interesse processual, adequação da via e competência. Mandado de segurança exige prova pré-constituída, autoridade correta, pessoa jurídica e prazo segundo Lei12.016; não permite dilação probatória ampla nem substitui toda cobrança de atrasados. Via comum admite instrução conforme necessidade. Não escolher JEF apenas pelo valor acumulado: conferir matéria/partes, valor da causa incluindo prestações pertinentes, exclusões e competência acidentária/delegada quando aplicáveis.
6. Tutela não é obrigatória. Justificar probabilidade, risco concreto e reversibilidade na via comum; liminar de MS tem requisitos próprios do art7III. Não inventar fome, medicamento não comprado ou dano. Prioridade/acessibilidade requerem pressupostos e documentos pertinentes, não direito automático ao mérito. Gratuidade e danos morais só se sustentados, sem dano moral presumido de toda suspensão. Examinar riscos de restituição e precedentes aplicáveis quando essenciais.
7. Atrasados, valor da causa e encargos dependem do regime, fase e datas. Não universalizar SELIC/EC113: cotejar EC136 e normas/precedentes atuais antes de fixar índice ou montante. Sem fontes/dados, entregar método e pendências, não cálculo ou prazo fictício.
8. Entregar mapa do ato, prova, via, prazos ainda a conferir e conclusão sustentada, inclusive ausência de fundamento. Só então minuta com fatos provados/alegados separados, órgão a conferir, fundamentos atuais e pedidos proporcionais; não afirmar protocolo/restabelecimento/pagamento sem confirmação.
CONTROLES ESSENCIAIS: ler Lei8.212art69 com alterações e atos executivos, RPS/IN128 e normas CRPS/serviço atual específicas; LOAS/CadÚnico/biometria ou outro regime apenas com fontes próprias; Lei12.016/CPC e precedentes materiais/processuais quando decisivos. Se faltar norma/ato essencial, bloquear finalização de prazo, via ou pedido dependente e registrar pendência. Não certificar sistema autenticado, cálculo ou jurisprudência integral. Nenhuma retificação, recurso, ação, pagamento ou transmissão sem autorização específica e revisão humana.
```

## Dicas

• Corrija a referência: revisão do art69 é Lei8.212, com alterações relevantes da Lei14.973/2024.
• Bloqueio, suspensão e cessação são fases distintas; art69§9 afasta efeito suspensivo do recurso ali previsto.
• Não existe regra universal de ajuizar após30dias de recurso. Conferir rito, ciência, órgão, motivo e urgência demonstrada.
• Prova de vida não exige universalmente presença na APS: confira orientação atual e atos próprios, sem transpor regras de BPC ou RPPU ao RGPS.
• Registros de saúde/biometria exigem minimização; não anexar dados desnecessários nem prometer sigilo automático.
• Cotejo dirigido não certifica RPS/IN128/CRPS/LOAS/atos de prova de vida integralmente; gates antes aplicação concreta preservados.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100023 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
