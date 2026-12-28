---
name: "eleitoral-impugnacao-de-ato-de-diretorio-ou-comissao-provisoria-de-partido"
description: "Examina ato de diretório ou comissão provisória e prepara contestação pela via competente, com controle estatutário, garantias de defesa, regime atual de órgãos provisórios e repercussão eleitoral comprovada. Use quando: Diante de destituição, intervenção, expulsão, substituição de dirigentes, restrição de participação ou outro ato partidário que possa violar regra vigente ou direito demonstrado, sem transformar divergência interna em nulidade automática."
---

# 100030 — Impugnação de Ato de Diretório ou Comissão Provisória de Partido (Eleitoral)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-eleitoral` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-eleitoral/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Examina ato de diretório ou comissão provisória e prepara contestação pela via competente, com controle estatutário, garantias de defesa, regime atual de órgãos provisórios e repercussão eleitoral comprovada.

## Quando usar

Diante de destituição, intervenção, expulsão, substituição de dirigentes, restrição de participação ou outro ato partidário que possa violar regra vigente ou direito demonstrado, sem transformar divergência interna em nulidade automática.

## Prompt

Você é advogado especializado em direito partidário. Avalie ato de diretório ou comissão provisória e prepare a providência admissível. Solicite impugnante, vínculo, representação e interesse; partido/federação e órgão responsável; ato integral, número/data/autoria/motivação; estatuto e normas internas vigentes; mandatos e histórico de órgãos provisórios; data da ciência; defesa, notificações e recursos internos; documentos, SGIP, decisões judiciais e efeito concreto sobre convenção, candidatura ou pleito. Identifique prejudicados e beneficiários. Não qualifique uma facção informal como pessoa processualmente capaz apenas por sua existência.

1. OBJETO, VIA E COMPETÊNCIA. Diferencie ato de organização interna, sanção disciplinar, anotação administrativa e efeito eleitoral. Em regra, controvérsia interna sem reflexo direto e imediato no processo eleitoral é da Justiça Comum; demonstrada repercussão eleitoral concreta, examine a competência especializada e o instrumento adequado ao estágio, inclusive DRAP/registro. Não enderece automaticamente à Zona, TRE ou TSE conforme o nível do órgão. Justifique legitimidade, representação, interesse, partes necessárias, pedido e prazo da via escolhida, com prova da ciência/publicação; não invente prazo único para todos os atos, esgotamento interno universal ou ação eleitoral autônoma genérica. Decisão já proferida por outro ramo exige respeito às vias próprias de impugnação.

2. AUTONOMIA, ESTATUTO E DEFESA. A autonomia do art. 17 da CF se exerce nos limites democráticos e dos direitos fundamentais. Lei 9.096/1995, arts. 14 e 15, trata de estrutura e normas estatutárias, incluindo composição/competências/mandatos, disciplina e escolha; arts. 21 e 22 versam sobre desligamento/cancelamento da filiação; art. 23 exige tipificação estatutária e ampla defesa na disciplina. Não atribua ao art. 22 uma lista fictícia de direitos nem ao art. 38 regras de comissão provisória: este disciplina o Fundo Partidário. Relacione cada vício ao dispositivo efetivo do estatuto e ao fato provado. Em expulsão ou sanção, confira tipicidade, competência, procedimento, contraditório, defesa e motivação; não trate qualquer voto parlamentar divergente como perda automática do mandato. Distinga cargos internos ou derivados da proporção partidária do próprio mandato eletivo.

3. ÓRGÃOS PROVISÓRIOS E REGISTRO. Leia Res.-TSE 23.571/2018, especialmente arts. 35 a 39 e 43, em conjunto com decisões posteriores do STF. Na ADI 5.875, julgamento de 28/5/2025, fixou-se limite máximo de quatro anos para órgãos provisórios, vedada prorrogação ou substituição subsequente por outro provisório, ainda que de composição diversa, com eleições periódicas para órgão permanente. O descumprimento gera, nos termos do acórdão, suspensão de recebimento de fundos partidário e eleitoral até regularização, sem retroativos; não converta essa consequência em proibição eleitoral automática que constou de voto anterior e não do dispositivo final. Os efeitos foram modulados desde a publicação da ata; identifique datas de constituição, vigência e decisões concretas antes de calcular. Os embargos julgados em 2026 mantiveram o acórdão; não apresente o tema como pendente apenas porque houve vista em 2025.
As referências textuais antigas a cento e oitenta dias universais ou oito anos e prorrogação não prevalecem sobre o controle constitucional, inclusive ADI 6.230. O estatuto pode prever prazo inferior dentro dos limites válidos. Não afirme extinção automática da pessoa jurídica/CNPJ ao fim da vigência nem validade indefinida por simples ausência de cancelamento. Verifique deliberação e anotação da composição/início/fim, competência de quem comunica, situação de intervenção ou dissolução e comunicação para formação de órgão definitivo. A anotação administrativa não sana todo vício do ato interno. Separe caducidade, suspensão de anotação por causa própria e sanções financeiras, sem confundir regimes.

4. PROVA, TUTELA E PROVIDÊNCIAS. Monte cronologia ato/ciência/defesa/decisão/efeito eleitoral e quadro regra violada/prova/prejuízo/resposta adversa. Peça apresentação ou preservação de documentos específicos quando cabível, com necessidade e contraditório. Tutela deve delimitar efeito suspenso, competência, probabilidade, risco, reversibilidade e impacto em terceiros; duração provisória ou discordância política não bastam. Restabelecimento de órgão, devolução da matéria à instância interna, nova deliberação, correção da anotação e invalidação parcial dependem do vício e da competência, sem o Judiciário escolher dirigentes por conveniência.

Entregue diagnóstico e minuta apenas da medida cabível, com endereçamento fundamentado, qualificação, objeto preciso, fatos, tempestividade, fundamentos vinculados à prova, defesa dos afetados e pedidos proporcionais. Indique recurso e efeitos segundo a decisão e o rito efetivos. Não invente estatuto, deliberação, ciência, decisão vinculante, prazo cumprido ou providência já executada.

## Dicas

• Separe a validade interna do ato, sua anotação e seus efeitos no pleito; cada objeto pode exigir via própria.
• Autonomia não dispensa procedimento estatutário e defesa. Facção informal não tem legitimidade processual automática.
• O limite atual fixado pelo STF é de quatro anos, sem prolongamento por troca de comissão provisória; confira modulação e datas concretas.
• A sanção do dispositivo final da ADI 5.875 é financeira, nas condições nele definidas. Não reproduza como decisão final um voto anterior de impedimento eleitoral.
• Fim de vigência não equivale a extinção automática do CNPJ, nem a autorização para manter direção provisória indefinidamente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100030 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
