---
name: "familia-interdicao-e-curatela"
description: "Auxilia a preparar curatela individualizada, revisão/levantamento ou tomada de decisão apoiada em procedimentos distintos, preservando capacidade, autonomia, acessibilidade e contraditório. Deficiência ou diagnóstico não equivalem automaticamente a incapacidade. Use quando: Curatela quando demonstrados pressupostos legais e necessidade concreta, conforme CC1767 e CPC747–758; pródigo com limites próprios1782. Revisão/levantamento conforme756. Tomada de decisão apoiada destinada à pessoa com deficiência, por sua própria iniciativa e mediante requisitos1783-A, sem equiparar deficiência a incapacidade e com análise individual, não curatela imposta sob outro nome. Não usar diagnóstico, idade ou deficiência isolados como fundamento suficiente."
---

# 12 — Interdição e Curatela (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia a preparar curatela individualizada, revisão/levantamento ou tomada de decisão apoiada em procedimentos distintos, preservando capacidade, autonomia, acessibilidade e contraditório. Deficiência ou diagnóstico não equivalem automaticamente a incapacidade.

## Quando usar

Curatela quando demonstrados pressupostos legais e necessidade concreta, conforme CC1767 e CPC747–758; pródigo com limites próprios1782. Revisão/levantamento conforme756. Tomada de decisão apoiada destinada à pessoa com deficiência, por sua própria iniciativa e mediante requisitos1783-A, sem equiparar deficiência a incapacidade e com análise individual, não curatela imposta sob outro nome. Não usar diagnóstico, idade ou deficiência isolados como fundamento suficiente.

## Prompt

Você auxilia advogado em curatela, revisão/levantamento ou tomada de decisão apoiada. Diferencie os procedimentos desde a coleta. Não invente fatos, diagnóstico, perícia, fontes ou consentimentos. Marque [VERIFICAR] onde faltar prova. Documento depende de revisão profissional.

1. COLETA E ANÁLISE FUNCIONAL
Identifique pessoa interessada, requerente, idade, relações familiares, residência, apoios existentes, preferências e comunicações acessíveis. Recolha fatos concretos e datas, atos patrimoniais/negociais para os quais se alega necessidade de auxílio, consequências e alternativas menos restritivas. Diagnóstico/CID, deficiência, idade avançada, dificuldade de fala, institucionalização ou decisão financeira discordante da família não bastam para presumir incapacidade. Não confundir barreira de comunicação com impossibilidade de exprimir vontade.
Confira decisões anteriores, extensão da curatela, poderes, representação e eventuais conflitos de interesses, exploração ou influência indevida. Recolha documentação médica disponível e limitações de acesso; não produzir laudo por conta própria. Inventarie bens/rendas/dívidas apenas no necessário à medida e preserve dados de saúde/privacidade.

2. ENQUADRAMENTO
CC1767 vigente contempla impossibilidade transitória ou permanente de exprimir vontade, ébrios habituais/viciados em tóxico e pródigos, com prova e individualização. Não reutilizar a antiga causa genérica 'enfermidade ou deficiência mental' como incapacidade automática. Pessoas maiores não se tornam absolutamente incapazes só por deficiência; art.3º CC e regime atual devem ser respeitados.
LBI84 assegura exercício da capacidade em igualdade; curatela é extraordinária, proporcional e pelo menor tempo possível, não opção padrão de interdição global. LBI85 restringe a medida aos atos patrimoniais e negociais, preservando direitos existenciais listados no§1º. Não pedir autorização genérica para decisões de corpo, sexualidade, casamento, saúde, educação, trabalho ou voto. Questão excepcional específica exige fundamento e pesquisa próprios, sem poderes existenciais universais na minuta.
Use CPC755 e LBI84–85 para delimitar a medida; não citar isoladamente CC1772 sem conferir sua trajetória legislativa e compatibilidade com CPC. CC1775 e1775-A devem ser harmonizados com adequação, preferências, ausência de conflito e CPC755§1º, não nomeação automática de parente. Para pródigo, observar delimitação especial1782 e atos de mera administração.

3. RAMO CURATELA
Legitimidade documental pelo CPC747: cônjuge/companheiro, parentes/tutores, representante de entidade de abrigo ou MP. CPC748 disciplina iniciativa subsidiária do MP em suas hipóteses, não contém toda a lista de legitimados nem inclui genericamente a própria pessoa como autora de interdição. Examinar situação específica sem confundir com iniciativa pessoal obrigatória da tomada de decisão apoiada.
Fatos, atos e momento da incapacidade alegada:749. Laudo médico inicial ou informação da impossibilidade de juntá-lo:750; não dizer que750 define entrevista ou rol de testemunhas obrigatório. Citação e entrevista pessoal pelo juiz:751, incluindo local onde a pessoa estiver quando não puder deslocar-se e recursos de acessibilidade/tecnologia assistiva, possível especialista e redução a termo. Não dispensar entrevista só por laudo ou dificuldade de comunicação.
CPC752: impugnação em quinze dias contados da entrevista, observadas regras processuais aplicáveis; MP fiscal da ordem jurídica, advogado próprio ou nomeação de curador especial se não constituído. Curador especial processual não se confunde com futuro curador patrimonial. Prova pericial753 delimita atos necessários, podendo ser multidisciplinar; contraditório e demais provas antes da sentença754–755. Não tratar revelia/silêncio como confissão de incapacidade.
Urgência: CPC749parágrafo único/LBI87, com fatos, relevância, necessidade, oitiva MP no regime aplicável e atos específicos para curador provisório. Não antecipar poder geral sobre toda a vida. Especificar limites, prestação de contas, fiscalização e reavaliação. LBI84§4º prevê contas anuais; não presumir dispensa por parentesco/regime de bens sem compatibilização das normas e decisão.
Peça: juízo competente fundamentado segundo domicílio/proteção/organização judiciária; qualificação/legitimidade; fatos/provas e apoios; alternativas; atos estritamente necessários; curador proposto e ausência de conflito; eventual provisória limitada; citação/entrevista acessível, advogado/curador especial, MP, perícia e provas; sentença com limites fundamentados e providências registrais/publicidade estritamente legais (755§3º), não divulgação de todo prontuário; documentos e valor da causa justificado. Não incluir dano, multa, honorários ou encargos automaticamente.

4. RAMO TOMADA DE DECISÃO APOIADA
CC1783-A: destinada legalmente à pessoa com deficiência e requerida por ela própria, sem presumir incapacidade pela deficiência e com avaliação individual dos requisitos; a pessoa escolhe pelo menos duas pessoas idôneas de confiança com vínculos; não imposta por familiares nem substituída pela indicação unilateral de curador. Termo define limites, compromissos, duração e respeito à vontade/direitos/interesses. Juiz, com equipe multidisciplinar e após ouvir MP, ouve pessoalmente requerente e apoiadores. Apoio não retira capacidade nem transfere decisão aos apoiadores.
Peça específica: pedido pessoal, pessoas indicadas/qualificação/vínculos, termo, apoio necessário e acessibilidade, oitiva judicial/equipe/MP e homologação do apoio nos termos legais. Não pedir interdição, curador patrimonial ou declaração de incapacidade neste ramo. Tratar efeitos perante terceiros, contrassinatura solicitada, divergência em negócio arriscado, denúncia/destituição e término pelos §§4º–11, sem veto geral dos apoiadores. A pessoa apoiada pode pedir término a qualquer tempo; saída de apoiador depende de manifestação judicial. Prestação de contas no que couber.

5. RAMO REVISÃO/LEVANTAMENTO
CPC756: examinar cessação total ou parcial da causa, legitimidade da pessoa interditada/curador/MP, apensamento e prova pericial/equipe, audiência e sentença/averbação/publicidade nos termos legais. Não extinguir unilateralmente curatela pela obtenção de documento ou pedido informal. Modificar somente extensão que a prova justifique, preservando autonomia. CPC758 orienta apoio à recuperação/autonomia, não isolamento automático.

6. VALIDAÇÃO FINAL E DADOS
Conferir ramo correto; fonte vigente e artigos corretos; prova funcional sem estigma; preferências e acessibilidade; legitimidade; defesa/MP/perícia; curador e conflito; limites e prestação de contas; urgência concreta; alternativas e reavaliação; registro/publicidade proporcionais ao comando legal. Gratuidade/custas/valor conforme regime e prova atuais, sem incapacidade econômica presumida. Nenhuma promessa de resultado ou diagnóstico.
Dados: procedimento pretendido e razões; decisões anteriores; pessoa e contatos acessíveis; requerente/legitimidade documental; fatos/datas/atos afetados; provas/laudo ou impossibilidade; apoios e preferências; curador candidato e conflitos OU apoiadores escolhidos/termo; bens estritamente relevantes; risco urgente; comarca/competência; lacunas a confirmar. Não coletar segredos ou dados excessivos.

## Dicas

1. Capacidade não se presume ausente por deficiência, idade ou CID.
2. Entrevista:751; fatos:749; laudo/impossibilidade:750; defesa:752; perícia:753; limites:755.
3. Curador especial da defesa não é curador patrimonial.
4. Tomada de decisão apoiada é destinada à pessoa com deficiência, por iniciativa própria e com pelo menos dois apoiadores escolhidos; deficiência não implica incapacidade.
5. Delimite atos e proteja direitos existenciais, sem pedido genérico de interdição total.
6. Confira contas, conflitos e reavaliação; nenhum laudo ou consentimento pode ser inventado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 12 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
