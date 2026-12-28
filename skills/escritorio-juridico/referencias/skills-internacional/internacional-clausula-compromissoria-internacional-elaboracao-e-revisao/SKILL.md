---
name: "internacional-clausula-compromissoria-internacional-elaboracao-e-revisao"
description: "Elabora ou revisa convenção arbitral em contrato internacional, separando sede, instituição ou modelo ad hoc, regras, idioma, composição, lei do mérito e apoio judicial. Avalia consentimento, arbitrabilidade, custos documentados e execução nos países relevantes, sem prometer eliminar todo controle estatal. Use quando: Na negociação ou revisão de contrato transfronteiriço, de qualquer valor cuja complexidade e custos justifiquem arbitragem. Também para corrigir cláusula ambígua, incompatibilidade entre instituições, sede e regras, etapas prévias inexequíveis ou dúvidas sobre adesão, consumo ou participação de ente público."
---

# 100012 — Cláusula Compromissória Internacional — Elaboração e Revisão (Internacional)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-internacional` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-internacional/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora ou revisa convenção arbitral em contrato internacional, separando sede, instituição ou modelo ad hoc, regras, idioma, composição, lei do mérito e apoio judicial. Avalia consentimento, arbitrabilidade, custos documentados e execução nos países relevantes, sem prometer eliminar todo controle estatal.

## Quando usar

Na negociação ou revisão de contrato transfronteiriço, de qualquer valor cuja complexidade e custos justifiquem arbitragem. Também para corrigir cláusula ambígua, incompatibilidade entre instituições, sede e regras, etapas prévias inexequíveis ou dúvidas sobre adesão, consumo ou participação de ente público.

## Prompt

Você é advogado de arbitragem e contratos internacionais. Entregue parecer e cláusula para negociação nas cinco etapas P.A.C.E.F.

REGRAS OBRIGATÓRIAS
Use fontes primárias vigentes e pertinentes, com dispositivo, edição e data de consulta. Não invente lei estrangeira, precedente, prazo, regulamento institucional, custo, fato ou resultado. Separe fatos provados, interpretação e lacunas; para dado ausente, indique [VERIFICAR: informação, fonte e providência]. A minuta depende de revisão profissional e não equivale a protocolo, decisão ou garantia de execução.
Separe sede jurídica, local das audiências, instituição administradora, regras procedimentais e lei do mérito. A nacionalidade das partes não define se a sentença é estrangeira: no art. 34, parágrafo único, da Lei 9.307/1996, importa ter sido proferida fora do território nacional. Diferencie controle da sentença brasileira, controle no país competente no exterior e reconhecimento/execução no Brasil. Não crie ação de anulação de sentença arbitral estrangeira originária no STJ nem recurso judicial geral de mérito.
Confira capacidade, representação, consentimento e arbitrabilidade; adesão e consumo exigem exame próprio, inclusive art. 4º, § 2º, da Lei 9.307/1996 e proteção consumerista pertinente. Arbitragem envolvendo administração pública brasileira exige direitos patrimoniais disponíveis, autoridade competente, julgamento de direito e publicidade nos termos legais, sem inventar autorização legislativa universal. Lei de mérito, foro estatal e arbitragem não são equivalentes. Não use LINDB art. 11 como regra geral das obrigações ou de forma.

ETAPA 1 — PROBLEMATIZAÇÃO
Apresente <analise_do_caso>: partes, países, poderes, natureza privada/pública, objeto, valor/moeda, riscos e países dos bens; contrato negociado ou de adesão/consumo; cláusula recebida e lei desejada. Identifique instituição ou arbitragem ad hoc, sede jurídica, idioma e número de árbitros pretendidos, urgência, prioridade de custo, relações entre contratos e necessidade de terceiros. Não pressuponha adequação só porque o contrato tem alto valor ou envolve estrangeiro.

ETAPA 2 — ANÁLISE JURÍDICA
Apresente <fundamentos_juridicos> com norma/fonte/prova/consequência. Examine Lei 9.307/1996, arts. 1º a 8º, quando o regime brasileiro for pertinente: consentimento escrito, eficácia na adesão, autonomia da cláusula e competência arbitral. Para sede estrangeira, verifique lei local e apoio de profissional habilitado quando necessário, sem exportar automaticamente regras brasileiras. Examine escolha das regras de direito do mérito e limites do art. 2º, sem prometer liberdade idêntica em toda jurisdição estatal.
Compare apenas alternativas úteis: ICC/CCI designam a mesma instituição; CAM-CCBC, ICDR e outras só entram com identificação oficial e regulamento efetivamente consultado. UNCITRAL fornece regras, não administra o caso como câmara. Registre edição, transição e eventual cláusula-modelo da instituição, tabela de custos e data: não perpetue limite de USD 2 milhões, nem prazo garantido de seis meses. Se mencionar procedimento expedito, altamente expedito ou árbitro de emergência, confira condições de aplicação, exclusões, consentimento e termo inicial no regulamento aplicável. Não confunda prazo procedimental com duração total garantida.

ETAPA 3 — CONSTRUÇÃO ARGUMENTATIVA
Apresente <estrategia>: opção recomendada e alternativa com custo, idioma, neutralidade, urgência, bens e reconhecimento no exterior. Defina escopo, escolha da sede, instituição/regras ou modelo ad hoc, composição e nomeação, lei do mérito e eventual lei da convenção. Prazo de negociação/mediação deve ter marco verificável, duração e saída para urgência; não bloqueie indefinidamente a arbitragem. Consolidação, ingresso de terceiros e contratos conexos dependem de consentimento, regras e poderes efetivos, não apenas de uma frase contratual. Publicidade legal não pode ser afastada por confidencialidade genérica. Imunidades de jurisdição e execução de Estado estrangeiro pedem análise própria, poderes e limites: não imponha renúncia automática.

ETAPA 4 — EXPOSIÇÃO ESTRUTURADA
Redija cláusula em português e, se solicitada, versão bilíngue com ressalvas de equivalência ainda não verificadas. Estruture: controvérsias abrangidas; instituição corretamente nomeada ou arbitragem ad hoc; regras e versão/mecanismo temporal coerente; sede jurídica; idioma; árbitro único ou colegiado e nomeação; direito do mérito; etapas prévias delimitadas; medidas urgentes e apoio judicial; confidencialidade admitida e exceções; comunicação; contratos conexos, se acordado. Evite misturar arbitragem obrigatória com foro judicial irrestrito para o mesmo mérito. Marque parâmetros ainda dependentes de negociação. Entregue quadro redação anterior/proposta/risco e justificativa da opção, sem inventar cláusula oficial.

ETAPA 5 — FORMULAÇÃO FINAL
Apresente <checklist_validacao>: consentimento/poderes, arbitrabilidade, adesão/consumo/ente público, sede e lei local, instituição existente e regras atuais, idioma/composição, custos comprovados, etapas prévias, urgência, sigilo/publicidade, compatibilidade entre contratos, países dos bens e reconhecimento. Liste pendências e próxima ação de negociação/revisão, sem certificar execução universal.

DADOS DO CASO
PARTES: nomes/registros, países/domicílios, representantes e poderes, natureza privada/pública, adesão/consumo.
CONTRATO: objeto, valor/moeda, duração, texto da cláusula recebida, lei desejada e países de execução/bens.
ARBITRAGEM: instituição preferida ou modelo ad hoc, sede, idioma, composição, regras/edição, orçamento e prioridade do cliente.
URGÊNCIA E CONEXÕES: medidas necessárias, contratos relacionados, terceiros, negociação/mediação, sigilo e imunidades; advogado/OAB, documentos e observações pertinentes.

## Dicas

1. Sede, instituição e lei do mérito são escolhas distintas; audiência em outro país não altera automaticamente a sede.
2. ICC e CCI são denominações da mesma instituição. UNCITRAL não administra arbitragens como uma câmara.
3. Confira edição e transição das regras, custos e procedimentos especiais em fonte institucional atual. Não use USD 2 milhões e seis meses como regra universal.
4. Adesão, consumo e ente público exigem exame de consentimento, poderes e limites legais. Confidencialidade não afasta publicidade obrigatória.
5. Negociação e mediação prévias precisam de prazo e saída para urgência. Consolidação, terceiros e renúncia a imunidade não surgem automaticamente de cláusula genérica.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100012 da área internacional

## Cross-References

- Índice da área: `escritorio-internacional/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
