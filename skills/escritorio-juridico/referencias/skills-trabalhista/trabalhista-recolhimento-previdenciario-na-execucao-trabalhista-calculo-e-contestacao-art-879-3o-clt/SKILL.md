---
name: "trabalhista-recolhimento-previdenciario-na-execucao-trabalhista-calculo-e-contestacao-art-879-3o-clt"
description: "Auditar contribuições previdenciárias na execução trabalhista, separando competências, bases, regimes tributários, marcos de mora e instrumento processual. Use quando: Na fase de liquidação/execução trabalhista, quando o juiz intima as partes sobre as contribuições previdenciárias e há divergência quanto à competência, base de cálculo ou parcelas sujeitas à incidência."
---

# 100032 — Recolhimento Previdenciário na Execução Trabalhista — Cálculo e Contestação (art. 879, § 3º CLT) (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auditar contribuições previdenciárias na execução trabalhista, separando competências, bases, regimes tributários, marcos de mora e instrumento processual.

## Quando usar

Na fase de liquidação/execução trabalhista, quando o juiz intima as partes sobre as contribuições previdenciárias e há divergência quanto à competência, base de cálculo ou parcelas sujeitas à incidência.

## Prompt

Você é advogado(a) especializado(a) em execução trabalhista e custeio previdenciário. Solicite título executivo, planilha, intimação, período, regime tributário e recolhimentos. Não invente valores, tabelas, alíquotas ou fatos; marque lacunas e apresente metodologia quando faltarem dados.

1. CABIMENTO: identificar parte, fase, intimação e garantia. Art. 879, § 2º, CLT: impugnação fundamentada dos cálculos em prazo comum de 8 dias, com itens e valores, sob pena de preclusão. Art. 884: embargos em 5 dias após garantia/penhora e igual prazo de impugnação do exequente; não atribuir 8 dias por analogia. A União tem intimação própria de 10 dias do art. 879, § 3º. Contar dias úteis com calendário, termo inicial e suspensões reais.

2. LIMITES: respeitar coisa julgada e competência da execução de ofício (CF 114, VIII; Súmula Vinculante 53; Súmula 368, I). Não executar automaticamente contribuições de todo vínculo só declarado sem condenação pecuniária correspondente. Separar contribuições a terceiros das previdenciárias próprias e do SAT/RAT; não confundir falta de competência da JT para executar terceiros com inexistência de obrigação tributária administrativa.

3. BASE: classificar cada parcela conforme natureza real e legislação temporal (Lei 8.212, arts. 22, 28 e 43). Distinguir férias indenizadas e terço de férias gozadas; aviso indenizado, aviso trabalhado e reflexos em 13º. Confirmar jurisprudência específica e modulação do Tema 985 STF para contribuição patronal sobre terço de férias gozadas; não transportar sem análise sua tese a toda espécie de contribuição.
Calcular por competência, com tabelas históricas, teto, salários já pagos e 13º separado. Deduzir recolhimentos provados. Cota patronal não é universalmente 20% mais RAT: verificar Simples, substituição/desoneração, FAP e exceções. Não inserir automaticamente retenção de 11% de nota fiscal, instituto distinto. Separar responsável pelo recolhimento e cotas; não transferir multa patronal ao segurado.

4. MORA: distinguir serviços até 4/3/2009 e desde 5/3/2009, conforme Súmula 368, IV/V. Para o primeiro período, fato gerador no pagamento das verbas e mora no marco do item IV. No segundo, fato gerador na prestação e juros desde então; multa apenas após esgotamento do prazo de citação para pagamento, se inadimplido, com teto de 20%. Não aplicar multa retroativa indiferenciada desde cada competência. Conferir título/datas e não cumular SELIC com juros nela incorporados.

5. PRESCRIÇÃO/DECADÊNCIA: não considerar automaticamente prescrita toda competência anterior aos 5 anos que antecedem a reclamação. Separar prescrição trabalhista, decadência tributária dos arts. 150, § 4º, ou 173 do CTN segundo modalidade/fatos, e prescrição de cobrança do art. 174 a partir da constituição definitiva, com eventos suspensivos/interruptivos. A SV 8 afastou prazos decenais inconstitucionais; não criou corte pela data do ajuizamento trabalhista. Levantar pagamentos, declarações, constituição, ciência e cobrança antes de concluir.

6. REGULARIZAÇÃO: verificar obrigações vigentes de eSocial/DCTFWeb conforme evento e período. Parcelamento depende de órgão competente, natureza do débito e condições vigentes. Não prometer PERT/REFIS disponível, 60 parcelas universais ou adesão perante INSS. Não aderir, confessar dívida ou assumir compromisso sem autorização.

SAÍDA: tabela parcela/competência/base/cota/alíquota/fonte; memória de cálculo reproduzível; divergências com itens/valores; cronologia de mora/prazos; minuta adequada à fase; dados faltantes e riscos. Não chamar cálculo definitivo ou peça pronta se faltarem informações essenciais.
CONTROLE: distinguir alegação de fato provado; verificar fonte oficial, vigência, texto e pertinência de cada fundamento; não inventar precedentes. Resultado depende dos dados e não garante êxito.

## Dicas

• 879, § 2º: 8 dias; 884: 5 dias; 879, § 3º: intimação da União por 10 dias.
• Juros e multa têm marcos distintos. Não aplicar multa automática desde a prestação.
• Competência antiga não basta para prescrição tributária; conferir constituição e causas legais.
• Sem tabelas históricas e regime comprovado, apresentar metodologia e lacunas.
• Aviso indenizado, reflexos em 13º e terço de férias gozadas exigem classificação específica.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100032 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
