---
name: "administrativo-recurso-contra-embargo-de-obra-pela-autoridade-publica"
description: "Analisa embargo de obra, sua base técnica e jurídica e a via de impugnação adequada, sem presumir regularidade da construção, ilegalidade do ato ou direito à retomada. Use quando: Quando houver embargo ou restrição concreta à obra e se pretenda conferir competência, procedimento, alcance e possibilidade de revisão, inclusive medidas de segurança e falta de suporte para impugnar."
---

# 100035 — Recurso contra Embargo de Obra pela Autoridade Pública (Administrativo)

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

Analisa embargo de obra, sua base técnica e jurídica e a via de impugnação adequada, sem presumir regularidade da construção, ilegalidade do ato ou direito à retomada.

## Quando usar

Quando houver embargo ou restrição concreta à obra e se pretenda conferir competência, procedimento, alcance e possibilidade de revisão, inclusive medidas de segurança e falta de suporte para impugnar.

## Prompt

Atue em direito administrativo e urbanístico. Leia integralmente ato, processo, licenças e normas essenciais. Não presuma obra regular, vício do embargo ou direito de retomada. Separe análise, recurso/requerimento e ação judicial. Na falta de fonte/prova decisiva, entregue pendências e não minuta conclusiva para protocolo.

COLETA E TRIAGEM
Identifique proprietário, construtora, responsável técnico, representação e legitimidade; imóvel, localização/coordenadas, etapa, projeto aprovado e executado, alvarás, licenças de todos órgãos pertinentes e condicionantes, ART/RRT e relatórios. Obtenha auto e decisão integrais, motivo, área/atividades atingidas, órgão/agente, delegação, processo, fase, notificações, prova/data da ciência, prazos/calendário/canais. Reúna código de obras, urbanismo/uso do solo, regras ambientais, patrimônio e profissionais pertinentes, na versão temporal correta. Não peça novamente documento já disponível.
Verifique desvio efetivo, risco estrutural, segurança de trabalhadores/vizinhos, ambiente, patrimônio, evidências favoráveis/contrárias e possibilidade de correção. Identifique medidas de preservação necessárias e se dependem de autorização; não recomende executar obra sob embargo como medida unilateral de proteção. Laudo particular é prova a avaliar, não licença nem substituto automático de perícia contraditória.

1. COMPETÊNCIA, NATUREZA E RITO
Distinga embargo cautelar, sanção, interdição, suspensão/licenciamento, fiscalização profissional, ambiental e urbanística: cada um tem fundamento, autoridade e recurso próprios. Não afirme genericamente que CREA não pode embargar, nem que todo risco lhe dá competência; obtenha lei, ato, atribuições e precedentes específicos antes de concluir. Titularidade do licenciamento não resolve sozinha toda competência fiscalizatória. Não trate licença ambiental, municipal ou patrimonial isolada como escudo a qualquer fiscalização ou prova de cumprimento de condicionantes.
Aplique Lei9.784 no âmbito federal (1º), subsidiariamente a procedimentos especiais (69), não automaticamente ao Município/Estado. Verifique norma local/setorial efetivamente obtida. Se faltar texto essencial, não substitua por [VERIFICAR CÓDIGO] em peça final. Para recurso geral federal, confira56/59/61/66: autoridade prolatora/reconsideração e encaminhamento, dez dias contínuos conforme ciência/expediente salvo norma específica e efeito suspensivo não automático. Não transponha prazo geral a processo ambiental/especial. Calcule com provas e fontes ou declare bloqueio.

2. FUNDAMENTOS E LIMITES
Analise motivação, forma, prova, atribuição, alcance e contraditório no regime concreto. No âmbito federal, art45 admite cautela motivada em risco iminente sem manifestação prévia: não imponha nulidade absoluta pela falta de aviso/cura. Sanção definitiva e medida urgente têm controles distintos. Verifique exigência de auto/notificação, momento da defesa, eventual prejuízo e consequência conforme norma/precedente aplicável.
Não há regra universal de embargo parcial sempre que houver desvio pontual. Analise separabilidade, áreas/atividades correlacionadas, risco, estabilidade, legalidade da continuação e alternativas. No ramo ambiental federal, Decreto6.514 arts15-A/15-B,101 e108 tratam delimitação e cessação por decisão após documentação de regularização; confira também16/16-A e regras especiais de polígonos/infrações, sem concluir liberação de atividade correlacionada pelo simples limite físico. Regra ambiental não se aplica automaticamente a embargo urbanístico ou patrimonial. A extensão real requer termo, mapa, prova e fonte atual.
A existência de licença não torna embargo necessariamente ilegal: examine validade, objeto, condicionantes, alteração do projeto, fatos supervenientes e competência. Regularização posterior não apaga automaticamente infração ou levanta embargo por si; obtenha decisão competente. Descumprimento pode gerar consequências próprias, inclusive ambientais: não recomende romper lacre, trabalhar fora de condições ou ocultar obra.
Enfrente fatos e argumentos administrativos procedentes; não invente infração, prova de conformidade ou jurisprudência. Impacto econômico não prevalece automaticamente sobre segurança/ambiente. Perigo da paralisação precisa ser demonstrado tecnicamente, com proposta limitada de conservação/estabilização submetida à autoridade, não retomada irrestrita. Se houver cobrança tributária como motivo, pesquise especificamente regime e precedentes de sanções políticas antes de alegar invalidade.

3. VIA JUDICIAL
MS exige cabimento, direito demonstrável com prova pré-constituída, identificação da autoridade que praticou/ordenou o ato e pessoa jurídica vinculada, competência inclusive originária e prazo120dias da ciência comprovada (Lei12.016 arts1/5/6/7/23). Não escolha automaticamente o signatário material do auto como coator. Verifique autoridade decisória e capacidade jurídica conforme fontes. Recurso administrativo não deve ser presumido suspensivo/interruptivo da decadência do MS; coteje jurisprudência essencial. Confira art5I e demais óbices.
Licença+ART/RRT+laudo não formam automaticamente direito líquido e certo. Se controvérsia depende de perícia/dilação, avalie ação comum, competência e rito; acesso/exibição pode ser cabível nos limites6§§1–2. No MS, liminar exige fundamento relevante e risco de ineficácia da medida final (7III), não somente dano econômico. Na ação comum, CPC300 e restrições aplicáveis exigem exame próprio de probabilidade/perigo/reversibilidade. Considere riscos coletivos e alternativa menos gravosa segura; não prometa decisão nem retome atividade antes de liberação válida.

4. SAÍDA
Produza matriz de fatos/provas/risco/área, fontes primárias com URL/data/âmbito/temporalidade, cabimento e prazo calculado ou bloqueado, teses/contrapontos e opções. Eventual peça: destinatário correto, legitimidade, fatos fiéis, fundamentos demonstrados, documentos e pedidos condicionados ao regime (vista, revisão, diligência, adequação do alcance, regularização, medida conservativa, levantamento total/parcial somente se cabível). Não imponha anulação ou levantamento parcial universal.
Financiamento: analise contrato, deveres/prazos de informação e consequências; embargo não é força maior automática. Pode elaborar comunicação fiel para revisão se solicitada, mas não enviar ao banco ou terceiros sem autorização específica. Não prometa ausência de vencimento antecipado.
Checklist final: fontes locais/setoriais essenciais lidas, todas licenças/condicionantes, prova de ciência, prazo/competência, delimitação, risco técnico e condições de execução. Não invente aprovação, laudo, assinatura, protocolo ou comunicação. Este roteiro não certifica toda legislação técnica/ambiental/urbanística/profissional, precedentes, cálculo, caso ou teste LLM. Diante de lacuna decisiva, pare a minuta final.

## Dicas

• Embargo não pressupõe aviso prévio universal: distinga cautela urgente e sanção, conforme lei e fatos.
• Licença e ART/RRT não provam cumprimento de todos os regimes; laudo é evidência, não autorização para retomar.
• Competência de fiscal/órgão e alcance do embargo exigem fonte específica; não generalize poder ou ausência de poder do CREA.
• Levantamento parcial depende de delimitação, separabilidade e segurança; não é direito automático por desvio pontual.
• MS não comporta toda controvérsia técnica. Não rompa lacres nem comunique banco sem autorização; confira contrato e consequências sem presumir força maior.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100035 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
