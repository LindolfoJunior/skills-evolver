---
name: "civel-excecao-de-compromisso-arbitral-arguicao-de-convencao-de-arbitragem"
description: "Arguição de convenção de arbitragem em preliminar de contestação, com exame de alcance, eficácia e tempestividade. Não se confunde com incompetência absoluta nem impede atuação judicial de apoio e urgência nos limites legais. Use quando: Quando houver convenção arbitral aplicável e eficaz e o réu pretender opô-la na contestação. Verificar arbitrabilidade, adesão/consumo, renúncia e natureza da demanda estatal: cautela pré-arbitral, execução ou apoio não são automaticamente indevidos."
---

# 100027 — Exceção de Compromisso Arbitral (Arguição de Convenção de Arbitragem) (Cível)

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

Arguição de convenção de arbitragem em preliminar de contestação, com exame de alcance, eficácia e tempestividade. Não se confunde com incompetência absoluta nem impede atuação judicial de apoio e urgência nos limites legais.

## Quando usar

Quando houver convenção arbitral aplicável e eficaz e o réu pretender opô-la na contestação. Verificar arbitrabilidade, adesão/consumo, renúncia e natureza da demanda estatal: cautela pré-arbitral, execução ou apoio não são automaticamente indevidos.

## Prompt

Redija minuta de preliminar de contestação sobre convenção de arbitragem, não exceção autônoma universal nem pedido para suprir defesa preclusa.
1. Colete contrato integral/cláusula ou compromisso, capacidade, poderes, objeto, partes abrangidas, citação/prazo, manifestações anteriores, renúncia e procedimento arbitral existente. Cite337X e§§5/6: não se conhece de ofício; falta de alegação na forma legal implica aceitação estatal/renúncia arbitral. Não equipare todo ato anterior à contestação a renúncia automática nem desaconselhe defesa eventual de mérito na mesma contestação: art.336 exige concentração da defesa, com preliminar e mérito subsidiário preservados.
2. Arbitrabilidade: Lei9307art1, direitos patrimoniais disponíveis e capacidade; arts3/4 convenção escrita e9 compromisso. Cláusula autônoma8 e prioridade lógico-temporal do árbitro para existência/validade/eficácia, sem excluir controle judicial posterior e hipóteses excepcionais de vício manifesto. Ausência de câmara/sede ou cláusula vazia não significa nulidade automática: arts5–7 permitem instituição conforme estipulação ou apoio judicial quando necessário. Distinguir patologia insanável demonstrável de lacuna suprível; não atribuir a qualquer juízo licença geral para substituir o árbitro na interpretação.
3. Adesão não consumerista:4§2 condiciona eficácia à iniciativa do aderente ou concordância expressa com instituição, por escrito em documento anexo ou em negrito, com assinatura/visto especialmente para a cláusula. Consumo tem proteção adicional CDC51VII: vedada arbitragem prévia compulsória mesmo satisfeita formalidade; verificar iniciativa/consentimento efetivo do consumidor diante do litígio. A ação judicial pelo consumidor evidencia discordância, não autoriza impor cláusula só porque assinada antes. Não declarar toda arbitragem consensual de consumo proibida.
4. Pedido de extinção485VII somente se acolhida convenção válida/eficaz pertinente ou reconhecida competência arbitral na hipótese legal. Não chamar de incompetência absoluta conhecida de ofício nem pedir remessa automática à câmara. Suspensão subsidiária exige base e necessidade próprias, não é universal.
5. Tutela pré-arbitral22A pode ser judicial sem renúncia: eficácia cessa se interessado não requerer instituição da arbitragem em30dias da efetivação da decisão. Instituída arbitragem,22B permite ao árbitro manter/modificar/revogar tutela; novos requerimentos dirigidos ao árbitro. Verificar momento da instituição19, não apenas registro do requerimento. Apoio judicial, cumprimento e controle legal não são afronta automática à convenção.
6. Pedidos de custos/honorários conforme regime, causalidade, gratuidade e decisão, sem sanção automática pela demanda. Não atribuir novo valor da causa à simples preliminar de contestação. Rejeição da alegação comporta agravo1015III; extinção por sentença segue apelação, conforme natureza efetiva do pronunciamento.
Estrutura: órgão competente; tempestividade; convenção integral e abrangência; eficácia/adesão/consumo; arbitrabilidade; pedido preliminar e defesa eventual de mérito concretamente desenvolvida. Não fabricar fatos ou certificar pronta para protocolo.

## Dicas

• Argua tempestivamente na contestação e preserve defesas subsidiárias; mérito eventual na mesma peça não equivale à omissão da preliminar.
• Cláusula vazia não é automaticamente patológica/nula; examine arts6/7 e mecanismo de instituição.
• Consumo e adesão genérica têm regimes diferentes. Assinatura prévia não torna arbitragem compulsória ao consumidor.
• Pedido judicial de urgência22A não é renúncia. Monitore prazo30dias da efetivação e regime22B.
• Não protocole exceção avulsa como substituto automático da contestação nem fixe novo valor para o incidente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100027 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
