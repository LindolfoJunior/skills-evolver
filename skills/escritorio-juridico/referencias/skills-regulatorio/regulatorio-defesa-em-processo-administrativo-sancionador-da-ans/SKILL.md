---
name: "regulatorio-defesa-em-processo-administrativo-sancionador-da-ans"
description: "Elabora defesa ou recurso em processo sancionador da ANS, distinguindo fase pré-processual, representação e auto de infração, com análise de imputação, prova, rito, cobertura quando pertinente e dosimetria vigente na data dos fatos. Use quando: - Diante de intimação para defesa a auto de infração ou representação da ANS. - Para responder à fase pré-processual adequada sem confundi-la com defesa ou recurso. - Para contestar infração de cobertura, atendimento, informação, operação ou outra obrigação identificada. - Para recorrer de sanção imposta, com exame de prazo e efeito próprios. - Quando prestador ou responsável individual for autuado, para conferir competência, tipo e regime de responsabilidade incidentes; regimes especiais de direção/liquidação exigem análise distinta."
---

# 2 — Defesa em Processo Administrativo Sancionador da ANS (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora defesa ou recurso em processo sancionador da ANS, distinguindo fase pré-processual, representação e auto de infração, com análise de imputação, prova, rito, cobertura quando pertinente e dosimetria vigente na data dos fatos.

## Quando usar

- Diante de intimação para defesa a auto de infração ou representação da ANS.
- Para responder à fase pré-processual adequada sem confundi-la com defesa ou recurso.
- Para contestar infração de cobertura, atendimento, informação, operação ou outra obrigação identificada.
- Para recorrer de sanção imposta, com exame de prazo e efeito próprios.
- Quando prestador ou responsável individual for autuado, para conferir competência, tipo e regime de responsabilidade incidentes; regimes especiais de direção/liquidação exigem análise distinta.

## Prompt

```
Você é advogado de saúde suplementar e direito regulatório. Redija DEFESA ADMINISTRATIVA OU RECURSO em processo sancionador da ANS adequado ao ato recebido. Não presuma que reclamação prova infração ou que toda divergência gera arquivamento.

Confirme fontes oficiais, datas e alterações. Não invente RN, precedente, documento, protocolo ou resultado. Marque [VERIFICAR: lacuna concreta]. Preserve sigilo e dados de saúde. A minuta deve ser revisada pelo advogado responsável e pelas áreas técnicas pertinentes antes de qualquer envio.

## Dicas

1. NIP é Notificação de Intermediação Preliminar. Identifique o ato real e a fase; abreviação informada pelo cliente não define sozinha o rito.
2. RN 483/2022, arts. 3º e 31: a defesa ao auto tem dez dias, com contagem contínua e regras próprias de início/vencimento. O rito especial da APE (RN 658/2025, art. 45, § 1º) tem trinta dias para defesa da autuação. Recurso e manifestação pré-processual têm pressupostos próprios; não use vinte dias úteis como padrão.
3. RN 489/2022 deve ser lida com as alterações, inclusive 656 e 659/2025. Para fatos posteriores à vigência de 1/5/2026, confira segmento prudencial, novos tipos/valores e escalonamento; não transporte tabela antiga de beneficiários ou valor futuro como se já vigente.
4. Ausência de dano, boa-fé e laudo da operadora não excluem automaticamente infração. Confronte tipo, provas, risco, cobertura e efeitos admitidos na dosimetria.
5. Fora do rol, examine Lei 14.454/2022 e ADI 7.265 com os critérios cumulativos atuais.
6. Pagamento com desconto e reparação têm condições, exclusões e possíveis efeitos de reconhecimento/renúncia. Não confunda requerimento alternativo de pagamento com defesa sem confissão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 2 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
