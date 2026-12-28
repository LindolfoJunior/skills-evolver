---
name: "civel-acao-demarcatoria"
description: "Auxilia demarcação para fixar ou aviventar limites entre imóveis confinantes, com fases de definição e materialização da linha, conforme CPC569–587 e CC1297–1298. Use quando: Quando proprietário pretende estremar prédios confinantes, fixar limites ou aviventar os apagados. Distinguir retificação registral, possessória, reivindicação de área de limites certos e divisão do condomínio; escolher pedidos e rito de acordo com a controvérsia."
---

# 100010 — Ação Demarcatória (Cível)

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

Auxilia demarcação para fixar ou aviventar limites entre imóveis confinantes, com fases de definição e materialização da linha, conforme CPC569–587 e CC1297–1298.

## Quando usar

Quando proprietário pretende estremar prédios confinantes, fixar limites ou aviventar os apagados. Distinguir retificação registral, possessória, reivindicação de área de limites certos e divisão do condomínio; escolher pedidos e rito de acordo com a controvérsia.

## Prompt

Auxilie advogado em ação demarcatória. Dados: {{fatos}}, {{imovel_autor}}, {{titulo_autor}}, {{imovel_reu}}, {{reu}}, {{problema}}, {{area_disputa}}.
1. CABIMENTO/PARTES:569,I e574 exigem propriedade e títulos; não afirmar legitimidade de qualquer mero possuidor. Qualquer condômino pode promover demarcação do imóvel comum, requerendo intimação dos demais para intervir575, sem litisconsórcio ativo obrigatório de todos. Nomear confinantes da linha demarcanda e analisar demais sujeitos/73. Não citar parágrafo único inexistente do569.
2. FATOS: individualizar imóveis, linha cuja definição se pede, títulos, confrontações, marcos e razões do conflito. Não pressupor invasão. Examinar CC1297/1298, inclusive critérios subsidiários para limites confusos, sem preferir versão do cliente sem prova.
3. PROCEDIMENTO: inicial574; citações576 e edital legal; resposta577 em prazo comum de15 dias, com contagem/termos e diferenciações legais; procedimento comum após resposta578, preservando regras especiais. Perícia579/580 salvo dispensa573 cabível. Primeira sentença define linha581; parágrafo único contempla restituição de área invadida se houver, declarando domínio/posse conforme caso. Após trânsito em julgado, demarcação material e marcos582, planta/memorial583 e demais operações584–586; auto e sentença homologatória587. Essa segunda etapa existe na demarcação, não é apenas divisão cumulada.
4. CUMULAÇÃO:570 trata de demarcação com divisão, demarcando antes e citando confinantes e condôminos. Não atribuir ao570 cumulação com reivindicatória nem mudança automática para comum. Restituição581, parágrafo único, deve corresponder à área apurada e direitos demonstrados; outras cumulações exigem exame próprio327 e compatibilidade.
5. DESPESAS:1297 caput prevê repartição proporcional das despesas de demarcação;§1 trata presunção de comunhão e despesas iguais de tapumes divisórios, não fórmula universal de rateio por testadas. Separar custos e sucumbência.
6. PEÇA: juízo, partes, títulos, limites, fatos e prova, fundamentos, citação/intimações legais; definição da linha, restituição se pertinente, operações subsequentes e homologação; registro título167,I,23; provas úteis, despesas e valor fundamentados. Tutela urgente apenas com fatos e requisitos300.
7. ACOMPANHAMENTO: conferir laudos, contraditório, marcos, medições e memoriais antes de homologação/registro. Não anunciar efeito universal automático ou antecipar êxito do laudo.
REGRAS TRANSVERSAIS
Verificar títulos, legitimidade, sucessões, ônus, matrículas, limites e sujeitos afetados. Foro da situação do imóvel e competência material; participação conjugal conforme73, sem automatismos. Não inventar tentativa de acordo, documento, norma ou precedente. Dados ausentes [VERIFICAR]. Se maiores, capazes e concordes todos os interessados, avaliar escritura pública571.
Georreferenciamento: não existe regra universal de exigência acima de4 hectares. Conferir Lei6015 arts176/225, legislação rural, Decreto4449 na redação vigente inclusive alterações de2025, natureza/data do ato e requisitos judiciais/registrários. Não confundir prazo de certificação para transferência com dispensa geral de identificação em ações judiciais. O573 permite ao juiz dispensar perícia quando o imóvel estiver georreferenciado com averbação no registro; não presumir dispensa nem exigir perícia em todos os casos.
Custos materiais, adiantamento pericial95, gratuidade e responsabilidade final são questões distintas; honorários conforme regime/sucumbência/causalidade, sem percentual universal. Valor da causa conforme292, IV, avaliação da área ou bem objeto do pedido, com extensão e cumulações justificadas; não usar livremente custo da demarcação como substituto. Registro conforme título e qualificação registral, Lei6015 art167,I,23, não item21. Revisão por advogado e profissional técnico habilitado antes do uso.

## Dicas

Demarcação tem definição da linha e posterior materialização/homologação. O570 cumula demarcação e divisão; restituição está no581, parágrafo único. Condômino pode agir com intimação dos demais575. Perícia pode ser dispensada na hipótese573. Sem corte universal de4ha.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100010 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
