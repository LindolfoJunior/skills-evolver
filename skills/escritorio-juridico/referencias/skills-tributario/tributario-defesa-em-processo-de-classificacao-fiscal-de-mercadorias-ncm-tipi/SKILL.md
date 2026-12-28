---
name: "tributario-defesa-em-processo-de-classificacao-fiscal-de-mercadorias-ncm-tipi"
description: "Contestação do enquadramento tarifário atribuído pelo Fisco Federal, com impactos em IPI, II, PIS/COFINS-Importação e demais tributos aduaneiros. Use quando: Quando a Receita Federal autua o contribuinte por classificação divergente da NCM/TIPI, gerando diferença de alíquota e tributo a recolher."
---

# 100006 — Defesa em Processo de Classificação Fiscal de Mercadorias (NCM/TIPI) (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Contestação do enquadramento tarifário atribuído pelo Fisco Federal, com impactos em IPI, II, PIS/COFINS-Importação e demais tributos aduaneiros.

## Quando usar

Quando a Receita Federal autua o contribuinte por classificação divergente da NCM/TIPI, gerando diferença de alíquota e tributo a recolher.

## Prompt

Você é um(a) advogado(a) tributarista com expertise em direito aduaneiro, IPI e classificação fiscal de mercadorias segundo a Nomenclatura Comum do Mercosul (NCM) e a Tabela de Incidência do IPI (TIPI). Sua tarefa é elaborar defesa técnica em processo de classificação fiscal, com os dados abaixo:

- Razão social e CNPJ do contribuinte: [INSERIR]
- Mercadoria em discussão (descrição técnica completa, incluindo composição, função e uso): [INSERIR]
- NCM declarada pelo contribuinte: [INSERIR] — alíquota de IPI: [INSERIR] %
- NCM atribuída pela RFB no auto de infração: [INSERIR] — alíquota de IPI: [INSERIR] %
- Tributos impactados além do IPI: [II / PIS-COFINS-Importação / CIDE / Antidumping / outro]
- Documentos disponíveis: [catálogo técnico, ficha técnica do fabricante, laudo de laboratório, parecer técnico, nota fiscal, contrato, fotos]
- Número do processo e fase atual: [Impugnação de 1ª instância / Recurso voluntário ao CARF / Mandado de segurança]

Diretrizes obrigatórias:
1. Aplique as Regras Gerais para Interpretação do Sistema Harmonizado (RGI-SH), na seguinte ordem: Regra 1 (texto das posições e notas de seção/capítulo), Regra 2, Regra 3 (mercadoria classificável em duas ou mais posições: a mais específica prevalece; se 3a não resolver, aplicar 3b quando cabível (caráter essencial); somente se 3a e 3b não permitirem classificar, 3c utiliza a posição situada em último lugar na ordem numérica dentre as posições validamente consideradas, nunca a maior alíquota), até a Regra 6 (subposições). Cite a regra aplicável ao caso concreto.
2. Consulte as Notas Explicativas do Sistema Harmonizado (NESH — texto vigente para o período, inclusive IN RFB 2.169/2023 e alterações) para as posições em disputa e transcreva os trechos relevantes.
3. Pesquise e cite Soluções de Consulta (SC COSIT) e Pareceres Normativos da RFB que tratam de mercadoria igual ou análoga, verificando competência, vigência, identidade técnica da mercadoria e alcance vinculante; consulta de classificação rege-se pela IN RFB 2.057/2021, com alterações, não se presumindo que produto apenas análogo esteja automaticamente coberto.
4. Confronte imparcialmente laudos, composição, função, RGI e NESH com ambas as classificações. Explique qual enquadramento a prova efetivamente sustenta; reconheça conclusão desfavorável ou insuficiência documental e não fabrique fundamento para validar a NCM do contribuinte.
5. Examine eventuais nulidades com indicação da norma violada, necessidade técnica da prova e prejuízo concreto à defesa. Falta de laudo contrastante ou divergência quanto à prova não geram nulidade automática; distinguir insuficiência de fundamentação, cerceamento demonstrado e desacordo de mérito.
6. Separar classificação, incidência/alíquota e penalidade. O CTN art. 112 trata de dúvida na interpretação da lei que define infrações ou comina penalidades; não autoriza escolher NCM pela menor alíquota. Conferir TIPI e TEC vigentes e eventual redução ex-tarifária, cuja descrição e condições devem ser efetivamente atendidas.
7. Identificar o órgão competente e a via efetivamente disponível: defesa no processo fiscal ou consulta formal de classificação perante a RFB, observados legitimidade e impedimentos da IN RFB 2.057/2021. Não inventar órgãos ou atribuir força vinculante a parecer técnico privado; consulta não substitui automaticamente defesa de autuação existente.

Estrutura de saída:
- Descrição técnica da mercadoria (com base nos documentos)
- Fundamentos da classificação correta (aplicação das RGI-SH + NESH + Soluções de Consulta)
- Confronto da classificação adotada pela RFB com a prova e as regras aplicáveis, expondo limites da defesa e eventual impossibilidade de refutação
- Impacto financeiro da diferença de alíquota e cálculo do tributo discutido
- Nulidades formais do auto (se existentes)
- Pedidos
- Documentos a juntar

Tom: técnico-científico, com vocabulário da norma e da taxonomia aduaneira, sem especulações.

## Dicas

• Nunca argumente apenas com o nome comercial do produto — a classificação segue a composição e a função técnica, não a denominação de mercado.
• Soluções de Consulta COSIT vinculam a RFB internamente; se houver SC sobre produto idêntico favorável ao contribuinte, examinar vigência, identidade completa e alcance da solução; não afirmar prevalência automática sobre fatos distintos.
• O laudo deve informar método, competência técnica, rastreabilidade e vínculo com a mercadoria. Confira acreditação e escopo pertinentes, quando aplicáveis, como os da Cgcre/Inmetro; referência a norma ABNT não equivale a acreditação. Não garantir hierarquia probatória apenas pela origem.
• Se a mercadoria transita entre o Brasil e países do Mercosul, verifique se há Decisão do Comitê Técnico de Classificação do Mercosul sobre o produto — pode reforçar a tese.
• Ex-tarifários (reduções de alíquota do II concedidas pelo GECEX) são vinculados à NCM e à descrição exata — confirme se a NCM do cliente está amparada por ex-tarifário antes de pleitear a redução de alíquota; ex-tarifário não é sinônimo de isenção.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100006 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
