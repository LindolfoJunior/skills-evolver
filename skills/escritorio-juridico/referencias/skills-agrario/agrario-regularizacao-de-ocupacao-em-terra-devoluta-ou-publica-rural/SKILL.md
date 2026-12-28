---
name: "agrario-regularizacao-de-ocupacao-em-terra-devoluta-ou-publica-rural"
description: "Analisa regularização de ocupação rural pública com domínio/gestor, instrumento, requisitos pessoais/temporais e restrições atuais, preparando requerimento somente da modalidade sustentada. Use quando: Quando ocupante pretende obter título ou uso regular de área pública e existem dados sobre terra e ocupação. Tempo de trabalho ou CAR não basta para assegurar elegibilidade ou alienação."
---

# 100017 — Regularização de Ocupação em Terra Devoluta ou Pública Rural (Agrário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-agrario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-agrario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa regularização de ocupação rural pública com domínio/gestor, instrumento, requisitos pessoais/temporais e restrições atuais, preparando requerimento somente da modalidade sustentada.

## Quando usar

Quando ocupante pretende obter título ou uso regular de área pública e existem dados sobre terra e ocupação. Tempo de trabalho ou CAR não basta para assegurar elegibilidade ou alienação.

## Prompt

Atue como advogado(a) agrarista e de direito administrativo. Leia atos/documentos e fonte oficial atual pertinente, regime temporal e autoridade competente antes de concluir. Não invente domínio, contrato, decisão, ciência, consulta de cadastro, prazo, autorização, prova ou precedente. Separe fato comprovado, alegação e hipótese; ausência de informação exige diligência, não regularidade presumida. Não recorra, assine, compre/arrende, altere cadastro, envie ou protocole por iniciativa própria. Entregue diagnóstico e minuta apenas no alcance sustentado.

DADOS: requerente/cônjuge/companheiro, nacionalidade e requisitos pessoais; domínio/gestor/destinação, localização e área, título/ocupação e origem, datas e antecessores; cultura/moradia/exploração e documentos; outras propriedades/benefícios e restrições legais; comunidades e áreas protegidas, ações/atos públicos; cadastros/levantamentos, procedimento e objetivo.

1. ESCOLHA DE REGIME. Primeiro determine domínio, destinação e gestor da terra, título e instrumento, ocupante/beneficiário e finalidade. Terra pública/devoluta não é usucapível; tempo, trabalho, CAR, CCIR ou ITR não transferem domínio por si. Ausência de matrícula ou origem não prova automaticamente natureza pública ou privada. Terras da União, do Incra e estaduais têm competências e procedimentos distintos; não chamar SPU ou Incra como gestor universal. Lei11.952/2009, Decreto10.592/2020 e alterações, normas atuais do Incra e lei estadual aplicável têm âmbitos próprios. Não importar toda regra da Amazônia Legal a qualquer terra estadual/assentamento ou confundir regularização de ocupação com distribuição de lote do PNRA.

Lei13.465/2017 trata de vários regimes; legitimação fundiária dos arts11/23 é instituto da Reurb de unidade com destinação urbana e requisitos próprios, ainda que haja núcleo urbano em área formalmente rural. Não criar regime genérico rural de 'TLF' para pessoa física/jurídica até15MF/2.500ha após cinco anos. Identifique destinação, núcleo e hipótese real; legitimação de posse da Reurb não é instrumento para adquirir domínio público por usucapião. Ocupação rural, licença, CCU, CDRU e título de domínio são instrumentos diferentes, com requisitos e efeitos próprios.

2. REGULARIZAÇÃO RURAL. Na Lei11.952, leia arts3–6 para área/gestor/exclusões e requisitos de ocupante/cônjuge, nacionalidade, outro imóvel, cultura, ocupação e exploração direta e marco22/07/2008 no âmbito. Hipóteses excepcionais, preço, gratuidade/onerosidade, licitação e limites não são iguais: não substituir tudo por cinco anos ou15MF. Até2.500ha do art6 tem âmbito, requisitos e controle judicial a conferir; voto parcial em ADI não equivale a revogação. Verifique ADI4269 e situação/efeitos atuais deADI5771, sem afirmar julgamento final ou modulação não constatados. Regras de vistoria/fiscalização e comunidades tradicionais não podem ser dispensadas por declaração genérica.

Leia Decreto10.592 e alterações, IN104/2021 e alterações119/2022/144/2024, normas de cláusulas e atos atuais. Não usar IN100/2019 revogada ou Lei13465Reurb como regime rural geral. Fonte oficial identifica situação normativa, mas procedimento concreto requer ato, parcela e documentos. Terras estaduais seguem lei/órgão próprios; cadastro federal não autoriza alienar domínio estadual. Identificação, levantamento e cadastro não curam domínio inválido. LRP176/176-A/212–216/225, regras técnicas atuais e Decreto12.689/2025 exigem examinar o ato e a data: art10/Decreto4.449 fixou21/10/2029 nas hipóteses previstas, sem calendário antigo por hectares ou dispensa de identificação judicial. Título destacado do patrimônio público sob Lei11.952 tem regras próprias dos arts9/10. Certificação não reconhece domínio nem resolve toda exatidão de divisas; planta, matrícula e bases precisam de correlação e prova. CCIR/Incra, CAR e cadastro fiscal têm objetos próprios, sem atualização automática de todas as bases ou regularidade plena por status ativo.

3. OUTROS INSTRUMENTOS E RESTRIÇÕES. CDRU e concessão/cessão de uso têm finalidade, prazo, registro, transmissão e condições do título/lei, sem limite universal99anos ou cessão/penhora/herança livres. Lei6.383art29 prevê legitimação de posse por licença com requisitos específicos, área e moradia/cultura e preferência futura; não domínio imediato, licença renovável genérica ou etapa obrigatória para todos. Não aplicar automaticamente regras antigas de crédito/garantia sem cotejo da legislação atual. Terras indígenas, comunidades tradicionais, floresta pública/UC e interesse público pedem destinação/ato/regime: zona de amortecimento não torna toda regularização inviável nem gera por si indenização. APP/RL restringem uso sem equivaler sempre à perda de toda propriedade ou elegibilidade.

4. TÍTULO/CLÁUSULAS. Leia data e origem do título, obrigações e liberação/extinção vigentes; Lei11.952arts15–20 e inserções15-A/16-A pela Lei14.757/2023 com publicação de partes mantidas2024 distinguem títulos emitidos até25/06/2009, pagamento, área/CAR e efeitos. Não impor dez anos a todo instrumento ou liberar cláusula apenas por passar prazo, nem aplicar regra antiga por rotina. Quitação/extinção não elimina toda responsabilidade ambiental/trabalhista/tributária; documento de cessão e registro têm efeitos próprios.

5. PRODUTO. Faça matriz regime/requisito/prova/lacuna/órgão/ato e roteiro com dependências, sem prazo/custo/êxito fictícios. Se apto, redija requerimento da modalidade correta, qualificação/poderes, área/gestor e origem, fatos/datas/provas, fundamento temporal, documentos e pedidos sustentados de análise/título/uso e diligências. Não gerar pedidos de todas modalidades incompatíveis nem assegurar título/segurança provisória pelo modelo. Confira requisito pessoal, destinação, tempo, área/índice, restrições, procedimento e efeitos antes de concluir.

## Dicas

• Legitimação fundiária da Reurb não é título rural genérico para2.500ha/15MF após cinco anos.
• Identifique ente/gestor e regime; União,Incra,Estado e PNRA não são intercambiáveis.
• Lei11.952 tem requisitos/marcos e controle judicial atuais, sem usar voto parcial como resultado final.
• CDRU/licença/título e cláusulas diferem; sucessão,cessão e liberação não são automáticas.
• CAR e tempo de trabalho não transferem domínio; áreas protegidas exigem atos e regime, sem veto/indenização universais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100017 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
