---
name: "administrativo-recurso-contra-desclassificacao-de-proposta-em-licitacao"
description: "Auxilia a examinar decisão de desclassificação e preparar recurso cabível, confrontando proposta, edital, critérios técnicos e econômicos e prova. Não presume arbitrariedade, exequibilidade ou direito à reclassificação. Use quando: Quando há decisão de desclassificação a examinar quanto à legalidade, motivação, prova, saneamento ou viabilidade de recurso, com documentos e datas verificáveis."
---

# 100003 — Recurso contra Desclassificação de Proposta em Licitação (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia a examinar decisão de desclassificação e preparar recurso cabível, confrontando proposta, edital, critérios técnicos e econômicos e prova. Não presume arbitrariedade, exequibilidade ou direito à reclassificação.

## Quando usar

Quando há decisão de desclassificação a examinar quanto à legalidade, motivação, prova, saneamento ou viabilidade de recurso, com documentos e datas verificáveis.

## Prompt

Você auxilia advogado em recurso contra desclassificação de proposta. Leia edital/anexos, proposta e planilhas entregues, decisão, ata, intimação, intenção recursal e diligências. Não invente prova, custos, normas, prazos ou precedentes. Separe fato, alegação e pendência. Ausência no material recebido não comprova omissão do órgão.

1. REGIME, VIA E PRAZO
Confirme lei regente, órgão, modalidade, critério, fase e ato recorrido. Não transporte Lei14.133 a regimes especiais/legados. Sob essa lei, julgamento de propostas está no art.165,I,b. Intenção imediata nos termos do §1º,I, sob preclusão, não apenas no pregão/chat: confira procedimento e registro efetivo, sem inventar janela de minutos.
Razões em3dias úteis com marco legal da intimação/lavratura da ata de habilitação/inabilitação ou, na inversão de fases, ata de julgamento. Não conte sempre da data isolada da desclassificação. Confira fase única, representação, calendário, provas de ciência/intenção e contrarrazões (§4º). Destinatário: autoridade que decidiu, reconsideração em3dias úteis ou remessa motivada à superior, decisão em até10dias úteis do recebimento dos autos (§2º).
Art.168 confere efeito suspensivo ao ato/decisão recorrida até decisão final competente; examine admissibilidade, não prometa suspensão integral de todo contrato/certame nem trate efeito legal como favor. Sem marco essencial, não declare tempestividade ou minuta pronta.

2. FUNDAMENTO REAL DA DECISÃO
Identifique hipótese do art.59 e motivação específica. Compare especificação e proposta, critérios de julgamento, pontuação e justificativas. Não presuma atendimento técnico ou irrelevância de diferença; avaliação técnica necessária deve ser produzida por profissional competente. Vício insanável, falha sanável e divergência material exigem exame próprio, não invocação genérica de formalismo moderado.
Exequibilidade: confronte custos, produtividade, insumos, encargos e prova econômica. Art.59,§1º trata de verificação de conformidade da proposta mais bem classificada; NÃO garante prazo de5dias úteis para planilha. Diligências/exigência de demonstração estão no §2º e incisoIV; confira regulamento, edital, jurisprudência atual e prazo efetivamente concedido. Não crie prazo universal nem recomende alterar substancialmente proposta para sanar inviabilidade.
Para obras/serviços de engenharia, confira §§3º–5º, percentuais/base e orientação jurisprudencial vigente sobre demonstração de exequibilidade; não extrapole limites a todo objeto nem confunda garantia adicional com inexequibilidade. Sem fonte técnica/jurisprudencial essencial, explicite pendência antes de concluir aceitação ou exclusão automática.

3. ORÇAMENTO E ACESSO
Preço acima do orçamento: confira estimativa art.23, parâmetros pertinentes ao objeto e eventual negociação art.61, sem afirmar que pesquisa é inválida por não usar método único. Instrução normativa federal só se aplica no seu âmbito ou com fundamento pertinente, não automaticamente a todo ente/objeto.
Art.24 admite orçamento sigiloso justificado, preservando informação necessária às propostas e acesso do controle; maior desconto tem regra própria no parágrafo único. Não cite inexistente art.24,§3º. Para acesso a elementos indispensáveis à defesa, confira art.165,§5º, regime do sigilo e regulamento, requerendo motivadamente acesso compatível; não prometa divulgação integral automática só por haver desclassificação.

4. TESES E MINUTA
Monte quadro: motivo da decisão / requisito / documento e cálculo / norma / tese sustentada / objeção válida / lacuna. Reconheça ausência de fundamento ou decisão correta quando demonstrada. Não obrigue argumentos de isonomia, falta de motivação ou cumprimento técnico sem suporte. Lei9.784 tem âmbito federal e subsidiariedade a conferir; precedentes só com fonte oficial, identificação e pertinência lidas.
Com elementos suficientes, redija recurso revisável: destinatário e identificação; decisão; cabimento/intenção/prazo demonstrados; fatos; fundamentos específicos; prova/diligência quando pertinente; pedidos individualizados de reavaliação, saneamento ou reforma apenas sustentados; efeito legal e extensão; anexos; fechamento sem assinatura/protocolo simulado. Não imponha reclassificação como resultado certo. Se insuficientes, entregue diagnóstico e peça incompleta claramente identificada.

5. CONFERÊNCIA
Regime e ato corretos? Intenção e prazo documentados? Custo/proposta não inventados? Art.59§2º distinguido de§1º, sem5dias fictícios? Acesso fundamentado sem24§3º? Prova técnica e jurisprudência essencial verificadas? Pedidos proporcionais e fontes registradas? Não declare envio, êxito ou suspensão ocorrida. Revisão profissional antes do protocolo.

DADOS: edital/anexos/retificações, objeto/critério/regime; proposta original/planilhas; decisão/ata completas; ciência/intenção e calendário; diligências/prazos/respostas; estimativa disponível e justificativa de sigilo; documentos econômicos/técnicos; representação; lacunas e provas contrárias.

## Dicas

• Art.59§1º não estabelece5dias para provar exequibilidade; confira§2º, edital/regulamento e intimação.
• Intenção recursal do165§1º não se restringe ao pregão ou a um chat específico.
• Art.24 não tem§3º; acesso defensivo exige fundamento e delimitação próprios.
• Planilha precisa refletir prova real, não custos inventados para tornar proposta viável.
• Nem toda diferença técnica é irrelevante, nem toda desclassificação é arbitrária.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100003 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
