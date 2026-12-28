---
name: "civel-acao-de-anulacao-de-negocio-juridico-por-vicio-de-vontade"
description: "Ação anulatória por erro, dolo, coação, estado de perigo ou lesão, com requisitos individualizados, conservação do negócio e decadência conforme o vício e seu marco legal. Use quando: Quando fatos e provas sustentem vício do consentimento e pedido anulatorio tempestivo. Diferenciar inadimplemento, mero arrependimento, nulidade, inexistência e revisão. Não exigir escusabilidade do erro como requisito autônomo nem excluir conservação do negócio nos arts. 144 e 157 § 2º do CC."
---

# 100002 — Ação de Anulação de Negócio Jurídico por Vício de Vontade (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Ação anulatória por erro, dolo, coação, estado de perigo ou lesão, com requisitos individualizados, conservação do negócio e decadência conforme o vício e seu marco legal.

## Quando usar

Quando fatos e provas sustentem vício do consentimento e pedido anulatorio tempestivo. Diferenciar inadimplemento, mero arrependimento, nulidade, inexistência e revisão. Não exigir escusabilidade do erro como requisito autônomo nem excluir conservação do negócio nos arts. 144 e 157 § 2º do CC.

## Prompt

Atue como redator jurídico para revisão por advogado. Produza ação anulatória com base em {{fatos}}, {{tipo_negocio}}, {{data_celebracao}}, {{partes}}, {{objeto_valor}}, {{vicio}} e documentos efetivamente disponíveis.
1. Faça quadro cronológico e indique o vício concreto, legitimidade, polo passivo e prova de cada requisito.
2. Erro: arts. 138–144, substancialidade e perceptibilidade em face das circunstâncias; art. 139 inclui erro de direito nos seus limites. Não acrescente escusabilidade como condição autônoma (Enunciado 12 CJF, orientação doutrinária não vinculante). Erro de cálculo permite retificação; oferta de execução conforme vontade real afasta prejuízo à validade pelo art. 144.
3. Dolo: causa determinante, art. 145; silêncio intencional pode ser dolo nos termos do 147. Dolo acidental gera perdas e danos, não anulação por si (146). Terceiro: beneficiário sabia OU devia saber (148); se não, negócio subsiste e responde o terceiro. Examine representação (149) e dolo bilateral (150).
4. Coação: temor fundado de dano iminente e considerável à pessoa, família ou bens; circunstâncias pessoais (151–152), terceiros e conhecimento real ou devido (154–155). Exercício normal de direito e temor reverencial não bastam (153). Coação física absoluta exige examinar ausência de declaração/inexistência ou regime de invalidade pertinente, sem atribuir art. 166 I, que trata de incapacidade.
5. Estado de perigo: grave dano, conhecimento da outra parte e obrigação excessivamente onerosa (156); para pessoa fora da família, decisão conforme circunstâncias, não uma regra genérica de equidade redutora. Lesão: necessidade premente ou inexperiência e desproporção nos valores da celebração; considerar suplemento suficiente ou redução do proveito no art. 157 § 2º, que evita anulação.
6. Decadência: quatro anos do término da coação (178 I); para erro, dolo, estado de perigo ou lesão, da realização do negócio (178 II), não da descoberta como regra. Diferenciar atos de incapazes (III) e hipótese residual do 179, sem transferi-las mecanicamente. Aplicar arts. 207–211 e transições pertinentes; calcular e demonstrar, jamais declarar tempestivo sem datas. Verificar confirmação e execução consciente nos arts. 172–176; anulabilidade não é pronunciada de ofício (177).
7. Pedidos: anulação precisamente delimitada; recomposição do art. 182 ou equivalente se impossível, observando 181 quando houver incapaz e 184 para parte separável; reparação adicional somente se fundamentos e danos comprovados, sem duplicidade. Não prometer restituição tributária automática nesta ação privada. Formular conservação/redução quando juridicamente adequada e coerente com a estratégia, não pedir anulação inevitável.
8. Redigir fatos, fundamentos por vício, demonstração temporal, provas, pedidos e valor da causa, apenas com fontes verificadas.
CONTROLES PROCESSUAIS: recolha documentos íntegros, datas, lei vigente na celebração e transições, partes e terceiros afetados, representação, execução das prestações, confirmações e processo anterior. Não invente fatos, tempestividade, prova, capacidade ou precedente. Defina competência estadual/federal, foro e litisconsórcio necessários; não fixe sempre vara estadual. Pedidos certos e determinados, ressalvadas hipóteses legais do CPC 324; valor da causa pelo CPC 292 II e demais incisos pertinentes à cumulação, evitando duplicar o mesmo proveito. Tutela provisória só com requisitos demonstrados do CPC 300 ou hipótese própria do 311, proporcionalidade e reversibilidade. Revelia não implica procedência automática: CPC 344–345. Honorários conforme regime e bases aplicáveis do CPC 85, sem percentual universal; danos exigem pressupostos e prova, não decorrem automaticamente da invalidade. Restituições: discriminar bens/valores, destinatário, compensações e limites legais; juros e correção com fundamentos, marcos e regime temporal próprio, inclusive Lei 14.905/2024, sem duplicar Selic com correção nela compreendida. Se requerida gratuidade, verificar ADC 80, marco de publicação da ata do mérito, modulação e prova de renda/patrimônio pertinente; não presumir suficiência universal de declaração. Não gerar peça final com alternativas não selecionadas: pendências essenciais devem constar em checklist separado para revisão profissional.

## Dicas

• Faça linha do tempo: coação conta da cessação; demais vícios aqui tratados, da realização (CC 178 I–II).
• Dolo pode ocorrer por omissão intencional; terceiro inclui conhecimento devido, não só efetivo.
• Confira conservação: CC 144, 157 § 2º e 172–176.
• Não confunda coação física com incapacidade do art. 166 I.
• Restituição, indenização e eventual tributo têm pressupostos próprios; não prometer devolução automática de tudo.
• Confirmar provas e jurisprudência do recorte, especialmente situações antigas e leis especiais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100002 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
