---
name: "tributario-denuncia-espontanea-tributaria-art-138-ctn"
description: "Avalia e prepara regularização por denúncia espontânea, distinguindo pagamento integral, depósito da importância arbitrada pela autoridade quando o tributo depender de apuração, débito previamente declarado e parcelamento. Quando cabível, o benefício abrange multa de mora, sem dispensar tributo e juros; não elimina automaticamente penalidades por obrigações acessórias autônomas. Use quando: Quando houver infração a regularizar antes de procedimento administrativo ou medida fiscal relacionados a ela. Avaliar a cronologia da declaração e do pagamento, as comunicações recebidas e a incidência do art. 138 do CTN; não presumir cabimento pelo simples pagamento tardio."
---

# 100011 — Denúncia Espontânea Tributária (art. 138 CTN) (Tributário)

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

Avalia e prepara regularização por denúncia espontânea, distinguindo pagamento integral, depósito da importância arbitrada pela autoridade quando o tributo depender de apuração, débito previamente declarado e parcelamento. Quando cabível, o benefício abrange multa de mora, sem dispensar tributo e juros; não elimina automaticamente penalidades por obrigações acessórias autônomas.

## Quando usar

Quando houver infração a regularizar antes de procedimento administrativo ou medida fiscal relacionados a ela. Avaliar a cronologia da declaração e do pagamento, as comunicações recebidas e a incidência do art. 138 do CTN; não presumir cabimento pelo simples pagamento tardio.

## Prompt

Você é um(a) advogado(a) tributarista sênior brasileiro(a), especialista em contencioso administrativo e planejamento de regularização fiscal.

O contribuinte identificou a seguinte situação de inadimplência tributária e deseja formalizar denúncia espontânea perante a autoridade competente:

[INFORME: tributo, período de apuração, valor do principal, causa do erro/omissão, se já há qualquer comunicação do Fisco ou início de procedimento fiscalizatório]

Sua tarefa é:

1. ANÁLISE DE CABIMENTO
   - Verificar se os requisitos do art. 138 do CTN estão presentes: infração cometida, regularização antes de procedimento administrativo ou medida de fiscalização relacionados à infração (art. 138, parágrafo único, CTN) e, se for o caso, pagamento do tributo devido e dos juros de mora; quando o montante depender de apuração, examinar a alternativa legal do depósito da importância arbitrada pela autoridade administrativa. Não confundir esse depósito específico do art. 138 com depósito genérico ou judicial de valor unilateralmente estimado. O parcelamento não equivale ao pagamento exigido pelo instituto.
   - Alertar expressamente se a situação envolver tributo sujeito a lançamento por homologação com DCTF ou EFD-Contribuições já transmitida, pois, nos termos da Súmula 360/STJ, 'o benefício da denúncia espontânea não se aplica aos tributos sujeitos a lançamento por homologação regularmente declarados, mas pagos a destempo' — a mera quitação tardia do que já estava declarado não basta. Distinguir débito declarado de diferença efetivamente não declarada, comprovando a cronologia, sem ocultar declarações anteriores.
   - Indicar que o parcelamento ordinário afasta a denúncia espontânea (posição consolidada do STJ em recurso repetitivo: o parcelamento não equivale a pagamento integral e não exclui a multa moratória).

2. CÁLCULO DOS ACRÉSCIMOS MORATÓRIOS
   - Detalhar os componentes a recolher: principal e juros segundo o regime legal do tributo e ente. Quando aplicável SELIC, não somar correção monetária ao mesmo período. Excluir multas abrangidas apenas após confirmar os requisitos do benefício; analisar separadamente penalidades por obrigações acessórias autônomas. A LC 236/2026 tornou expressa no art. 138 a inclusão da multa de mora, sem dispensar seus demais pressupostos.
   - Indicar o DARF ou guia correspondente ao tributo federal, estadual ou municipal. Se adotada a hipótese de depósito da importância arbitrada pela autoridade administrativa, indicar os documentos e procedimento específico, em vez de exigir pagamento integral já apurado.

3. PEÇA FORMAL DE DENÚNCIA ESPONTÂNEA
   Redigir comunicação escrita endereçada à autoridade fiscal competente contendo:
   a) Identificação completa do contribuinte (razão social, CNPJ/CPF, domicílio fiscal)
   b) Tributo e período a que se refere
   c) Descrição objetiva da infração cometida
   d) Declaração expressa de denúncia espontânea nos termos do art. 138 do CTN
   e) Comprovante do pagamento ou, na hipótese legal de montante dependente de apuração, documento do arbitramento administrativo e comprovante do depósito correspondente, conforme a via efetivamente cabível
   f) Requerimento de reconhecimento do benefício e exclusão das multas (moratória e de ofício)
   g) Data, assinatura do responsável e do advogado

4. RISCOS E RECOMENDAÇÕES
   - Alertar sobre o risco de a autoridade fiscal questionar o cabimento e orientar sobre impugnação administrativa caso a denúncia seja rejeitada (Decreto 70.235/1972 para tributos federais).
   - Mencionar se há necessidade de retificação de obrigação acessória (DCTF, EFD-ICMS, GIA, etc.) concomitante à denúncia.

Formate a resposta em seções numeradas. Cite apenas normas e precedentes existentes no direito tributário brasileiro.

## Dicas

• Verifique o início e o objeto do procedimento administrativo ou da medida de fiscalização, documentados; não equipare toda comunicação informal ou aviso de autorregularização a perda automática da espontaneidade.
• Parcelamento não equivale ao pagamento para denúncia espontânea: Tema 101/STJ. Preserve a alternativa específica de depósito da importância arbitrada pela autoridade administrativa quando o montante depender de apuração, prevista no art. 138. Eventuais reduções de programa específico têm fundamento próprio, sem equivalência automática ao art. 138.
• Débito regularmente declarado e pago fora do prazo não recebe o benefício: Súmula 360 e Tema 61/STJ. Não afirme omissão de declaração sem prova.
• Preserve comprovantes e cronologia de regularização, declaração e pagamento.
• Confira os juros e a legislação do ente, evitando duplicar SELIC e correção. Distinga multa moratória de penalidade autônoma por dever instrumental.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100011 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
