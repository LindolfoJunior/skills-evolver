---
name: "civel-acao-pauliana-fraude-contra-credores"
description: "Ação de impugnação de negócios em fraude contra credores, com análise dos arts. 158–165 do CC, anterioridade do crédito, insolvência, espécie do ato, terceiros e decadência. Distingue fraude à execução e regimes concursais especiais. Use quando: Quando a garantia patrimonial de crédito é prejudicada por ato enquadrável nos arts. 158–165 do CC, com insolvência preexistente ou provocada pelo negócio. Verificar legitimidade do quirografário ou credor cuja garantia se tornou insuficiente. Não presumir fraude pelo mero inadimplemento ou parentesco; distinguir ato gratuito, oneroso, garantia preferencial e fraude à execução."
---

# 100001 — Ação Pauliana — Fraude contra Credores (Cível)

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

Ação de impugnação de negócios em fraude contra credores, com análise dos arts. 158–165 do CC, anterioridade do crédito, insolvência, espécie do ato, terceiros e decadência. Distingue fraude à execução e regimes concursais especiais.

## Quando usar

Quando a garantia patrimonial de crédito é prejudicada por ato enquadrável nos arts. 158–165 do CC, com insolvência preexistente ou provocada pelo negócio. Verificar legitimidade do quirografário ou credor cuja garantia se tornou insuficiente. Não presumir fraude pelo mero inadimplemento ou parentesco; distinguir ato gratuito, oneroso, garantia preferencial e fraude à execução.

## Prompt

Atue como especialista em direito civil. Redija ação pauliana somente a partir de fatos documentados; identifique lacunas e não invente insolvência, má-fé, datas, jurisprudência ou cálculos.
COLETA: {{fatos}}, origem/data/valor do crédito, garantia e insuficiência, devedor, todos os contratantes e sucessivos adquirentes, natureza/data do negócio e registro, contraprestação/pagamento, patrimônio e dívidas antes/depois, provas da ciência do adquirente, processos/constrições, concurso/falência, urgência e proveito econômico.
1. CABIMENTO/PARTES: distinguir fraude contra credores da fraude à execução (CPC 792) e de revocatória falimentar; não transpor seus requisitos. Justificar competência. Integrar os contratantes atingidos e analisar terceiros sucessivos de má-fé (CC 161), titularidade atual e CPC 114–115; não decretar nulidade automática sem tratar saneamento do contraditório.
2. CRÉDITO: regra de anterioridade CC 158 §2º; a exceção jurisprudencial por fraude predeterminada contra credores futuros exige prova e precedente pertinente, não consta literalmente nesse parágrafo. Credores com garantia insuficiente: §1º. Não confundir constituição com vencimento/reconhecimento judicial do crédito.
3. ATO/PREJUÍZO: no gratuito/remissão, art. 158, dispensa-se ciência do adquirente, mas demonstram-se insolvência e prejuízo; no oneroso, art. 159, demonstrar notoriedade da insolvência ou motivo para conhecimento do outro contratante, sem exigir acordo secreto como requisito autônomo. Examinar documentos e contraprovas; parentesco isolado não prova fraude. Art. 163 presume fraudulentas garantias dadas pelo insolvente, não insolvência em todo ato gratuito. Art. 748 CC não rege insolvência. Considerar CC 160 (depósito pelo adquirente), 162 (pagamento antecipado) e 164 (negócios ordinários protegidos), se pertinentes.
4. PRAZO: quatro anos, CC 178 II, observando natureza do ato e marco efetivo; em alienação/doação imobiliária, jurisprudência STJ considera registro imobiliário, não automaticamente lavratura da escritura (AgInt no AREsp 2.206.114/SP, 2024). Coletar ambas as datas e circunstâncias; não aplicar descoberta subjetiva universal nem trasladar marco imobiliário a atos não sujeitos a registro. Examinar regras legais de decadência e transição, sem importar interrupções prescricionais automaticamente.
5. EFEITOS: explicitar fundamento da anulação prevista no CC e recorte jurisprudencial de ineficácia relativa, harmonizando causa e pedido; CC 165 destina vantagem ao acervo concursal, não exclusivamente ao autor nem exige litisconsórcio ativo de todos para essa destinação. Se somente preferência por hipoteca/penhor/anticrese, limitar ao parágrafo único. Não transformar vitória em pagamento exclusivo imediato. Restituição/equivalente: justificar suporte material, impossibilidade e sujeitos responsáveis, sem indenização automática contra qualquer adquirente.
6. TUTELA: só formular medida proporcional e individualizada mediante probabilidade e perigo concretos (CPC 300–301); distinguir cautelar incidental da antecedente (305–310), com seus ônus e prazos. Não ordenar indisponibilidade geral nem chamar toda cautelar de tutela antecipada.
7. PEÇA: qualificação, competência, fatos, legitimidade, tempestividade, requisitos separados, tutela se sustentada, pedidos coerentes e provas. Citação com consequências legais relativas, não confissão automática; custas/honorários conforme regime e sucumbência. Valor da causa fundamentado no CPC 292 II/§3º e conteúdo patrimonial/parte controvertida, não fórmula universal do menor entre crédito e bens. Não inserir gratuidade sem avaliação dos critérios atuais e documentação. Revalidar fontes e vigência no protocolo.

## Dicas

• Preserve cronologia do crédito, negócio, registro e patrimônio; dívida inadimplida não equivale a insolvência demonstrada.
• CC 163 refere-se a garantias concedidas pelo insolvente; não é presunção geral de insolvência de doador. CC 748 trata de transporte, não dessa prova.
• Em imóveis, confira registro além da escritura para decadência; não aplique automaticamente prazo contado da descoberta.
• Gratuidade do ato dispensa má-fé do adquirente, não os demais requisitos. No oneroso, investigue ciência/notoriedade, não simples suspeita por parentesco.
• A destinação ao acervo do art. 165 impede prometer benefício exclusivo ao autor; examinar preferências e concurso.
• Delimite tutela e sucessivos adquirentes, especialmente boa-fé; preserve contraditório e possibilidade de integração do polo.
• Fraude predeterminada é exceção jurisprudencial a demonstrar, não texto expresso do art. 158 §2º. Não confundir pauliana, fraude à execução e revocatória falimentar.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100001 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
