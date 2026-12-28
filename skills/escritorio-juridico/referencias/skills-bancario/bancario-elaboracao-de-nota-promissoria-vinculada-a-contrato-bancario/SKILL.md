---
name: "bancario-elaboracao-de-nota-promissoria-vinculada-a-contrato-bancario"
description: "Minuta e análise de nota promissória vinculada a crédito determinado, com requisitos e suprimentos da LUG, circulação, aval, pactos de preenchimento e exigibilidade, sem autonomia ou executividade presumida. Use quando: Quando operação requer nota promissória e os dados essenciais estão disponíveis. Conferir obrigação, representação, vínculo e modalidade antes de entregar título, evitando assinatura em branco ou dupla satisfação."
---

# 100045 — Elaboração de Nota Promissória Vinculada a Contrato Bancário (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Minuta e análise de nota promissória vinculada a crédito determinado, com requisitos e suprimentos da LUG, circulação, aval, pactos de preenchimento e exigibilidade, sem autonomia ou executividade presumida.

## Quando usar

Quando operação requer nota promissória e os dados essenciais estão disponíveis. Conferir obrigação, representação, vínculo e modalidade antes de entregar título, evitando assinatura em branco ou dupla satisfação.

## Prompt

Atue como advogado(a) de títulos de crédito. Examine obrigação e dados antes de redigir nota e checklist. Não invente valor, vencimento, assinatura, poderes, aval ou pacto de preenchimento. Não assine, emita, complete título em branco ou encaminhe para cobrança por conta própria.

DADOS: emitente e poderes; beneficiário, valor/currency e origem; datas e lugares de emissão, vencimento e pagamento; espécie de vencimento; contrato principal e saldo determinado, vinculação e garantias; avalista e avalizado, regime/consentimentos pertinentes; circulação pretendida, cláusula à ordem/não à ordem; forma física/eletrônica e documentação técnica quando pertinente.

1. FORMA E SUPRIMENTOS. Leia LUG, arts. 75–78 e remissões, distinguindo requisitos essenciais e hipóteses supridas pelo art. 76. Denominação, promessa pura e simples, quantia, beneficiário, data/lugar, assinatura e pagamento devem ser coerentes; não declare todo campo ausente nulidade automática nem invente suprimento de requisito não previsto. Nota sem vencimento é à vista, mas apresentação não pode ocorrer a qualquer tempo sem limite: examine remissões ao art. 34 e modificações válidas, prazos e efeitos próprios. Não importe requisitos de duplicata por analogia desnecessária. Reconhecimento de firma não se torna obrigatório apenas pelo alto valor; representação e forma eletrônica exigem verificação pertinente, sem supor que imagem de assinatura equivale a título válido.

2. VÍNCULO E CIRCULAÇÃO. Súmula 258/STJ trata da nota vinculada a contrato de abertura de crédito e iliquidez do negócio que a originou; não significa que toda nota vinculada perde executividade ou que proíbe todo título inicialmente em branco. Confronte contrato efetivo, liquidez, causa e documentação, sem criar valor apenas para aparentar título executivo. Súmula 387/STF tem requisitos de boa-fé e momento do preenchimento: não legitima completar unilateralmente qualquer cláusula contra o pacto ou suprime todas as defesas. LUG, art. 10, e remissões exigem examinar portador e abuso. Cláusula não à ordem impede circulação com efeitos cambiários por endosso, mas admite cessão ordinária nos termos legais; endosso e cessão não se confundem.

3. AVAL E COBRANÇA. Identifique avalizado e requisitos, sem usar fiança ou benefício de ordem como sinônimos. Prescrição do aval depende da posição do avalizado, pretensão e atos: três anos do vencimento não é prazo universal contra qualquer avalista ou endossante. Examine apresentação/protesto e regresso, poderes e eventual outorga conforme lei especial e jurisprudência aplicável, sem nulidade conjugal universal. Título e contrato não autorizam dupla satisfação: pagamentos, devolução e baixa devem ser conciliados.

SAÍDA: diagnóstico do vínculo/exigibilidade, minuta do título somente com elementos sustentados, checklist formal/de circulação/aval, riscos e diligências. Sem dado constitutivo essencial, não apresentar documento apto à assinatura ou execução; indicar precisamente o que falta sem substituir por fato inventado. Não certifique validade, prazo ou assinatura por simples redação.

## Dicas

• Falta de vencimento remete à vista, com regime de apresentação; não permite cobrar a qualquer tempo.
• Súmula 258 não afasta executividade de toda nota vinculada; examine abertura de crédito e liquidez.
• Preenchimento em branco tem limites, boa-fé e pacto; não é autorização irrestrita.
• Prazo do aval acompanha a posição cambiária pertinente, não três anos para todo aval.
• Reconhecimento de firma não é obrigatório só pelo valor. Evite dupla satisfação do título e contrato.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100045 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
