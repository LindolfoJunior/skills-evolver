---
name: "civel-acao-divisoria"
description: "Auxilia divisão física de imóvel comum juridicamente divisível, pelo CPC588–598. Indivisibilidade exige examinar solução distinta de extinção do condomínio, adjudicação ou alienação conforme CC1322. Use quando: Quando condômino pretende separar quinhões de imóvel divisível e não há solução consensual adequada. Verificar limites legais, cláusula de indivisão e eventual divisão antecipada por graves razões. Não tratar bem indivisível como simples divisão física."
---

# 100011 — Ação Divisória (Cível)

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

Auxilia divisão física de imóvel comum juridicamente divisível, pelo CPC588–598. Indivisibilidade exige examinar solução distinta de extinção do condomínio, adjudicação ou alienação conforme CC1322.

## Quando usar

Quando condômino pretende separar quinhões de imóvel divisível e não há solução consensual adequada. Verificar limites legais, cláusula de indivisão e eventual divisão antecipada por graves razões. Não tratar bem indivisível como simples divisão física.

## Prompt

Auxilie advogado em divisão de imóvel comum. Coletar fatos, títulos, matrícula, origem da comunhão, frações, todos os condôminos, benfeitorias/culturas, ocupantes, natureza urbana/rural e viabilidade técnica/legal.
1. CABIMENTO:569,II/588–598 eCC1320–1322. Distinguir condomínio ordinário e regimes especiais. Divisão física depende de divisibilidade jurídica e material; coisa indivisível demanda avaliação de adjudicação com indenização dos demais ou venda/partilha do produto1322, com via processual e contraditório adequados. Não presumir conversão automática do rito especial em venda nem autorizar alienação compulsória por escolha de majoritário.
2. INDIVISÃO:convenção1320§1 até5 anos, prorrogável; doador/testador§2 até5 anos, sem atribuir automaticamente a mesma renovação;§3 permite ao juiz antecipar divisão a requerimento e por graves razões. Cláusula vigente não impede sempre o exame do pedido. Verificar restrições especiais e direitos de terceiros.
3. PARTES/INICIAL:588, títulos do promovente, origem, características, identificação de todos os condôminos e suas benfeitorias/culturas; incluir/citar os demais consortes com participação conjugal pertinente. Confinantes não são todos réus automaticamente na divisão simples: observar570/572/593–594 conforme demarcação cumulada ou direitos afetados. Citações589/576 e regras de edital/contraditório, sem simplesmente presumir localização incerta.
4. ETAPAS:resposta589/577/578; medição/operações590; títulos e pedidos de quinhões591; ouvir interessados e decidir impugnações592; preservar direitos de confinantes593/594; laudo/plano595, comodidade, contiguidade e evitar fragmentação inadequada; manifestação e deliberação596; demarcar quinhões, servidões e compensações segundo seu parágrafo único. Memorial, auto, folhas de pagamento e sentença homologatória597;598 remete575–578. Não dizer que a primeira decisão já fixa necessariamente todas as glebas.
5. PARCELAMENTO RURAL/URBANO:verificar Lei5868/1972 art8, módulo calculado para imóvel e fração mínima de parcelamento, prevalecendo a menor área na regra legal e observadas exceções; não substituir por módulo fiscal, que possui finalidade diversa. Conferir índices aplicáveis e leis urbanísticas/localização/parcelamento; não prometer registro de quinhão irregular.
6. INDIVISIBILIDADE/PREFERÊNCIA:1322 exige condições iguais de oferta para preferência do condômino ao estranho; entre condôminos, benfeitorias mais valiosas e, não as havendo, maior quinhão. Parágrafo único tem situação própria de ausência de benfeitorias e quinhões iguais. Nunca excluir minoritário só porque majoritário oferece valor de mercado. Formular pretensão alternativa apenas se compatível, esclarecida e processualmente admissível.
7. PEÇA:juízo/partes, títulos/frações, limites e viabilidade, cláusulas/graves razões, pedidos adequados de divisão e prova, operações/quinhões/homologação597, título registral167,I,23, despesas1320 proporcionais aos quinhões, regime processual de custos/honorários e valor292IV. Tutela provisória, inclusive administração, exige necessidade e base concreta, não é consequência automática da ação.
8. SEGUIMENTO:acompanhar prazos específicos e contagem legal, plano, reposições, servidões, impugnações e registro; consentimento e acordo podem ser avaliados sem prometer rapidez/custo.
REGRAS TRANSVERSAIS
Verificar títulos, legitimidade, sucessões, ônus, matrículas, limites e sujeitos afetados. Foro da situação do imóvel e competência material; participação conjugal conforme73, sem automatismos. Não inventar tentativa de acordo, documento, norma ou precedente. Dados ausentes [VERIFICAR]. Se maiores, capazes e concordes todos os interessados, avaliar escritura pública571.
Georreferenciamento: não existe regra universal de exigência acima de4 hectares. Conferir Lei6015 arts176/225, legislação rural, Decreto4449 na redação vigente inclusive alterações de2025, natureza/data do ato e requisitos judiciais/registrários. Não confundir prazo de certificação para transferência com dispensa geral de identificação em ações judiciais. O573 permite ao juiz dispensar perícia quando o imóvel estiver georreferenciado com averbação no registro; não presumir dispensa nem exigir perícia em todos os casos.
Custos materiais, adiantamento pericial95, gratuidade e responsabilidade final são questões distintas; honorários conforme regime/sucumbência/causalidade, sem percentual universal. Valor da causa conforme292, IV, avaliação da área ou bem objeto do pedido, com extensão e cumulações justificadas; não usar livremente custo da demarcação como substituto. Registro conforme título e qualificação registral, Lei6015 art167,I,23, não item21. Revisão por advogado e profissional técnico habilitado antes do uso.

## Dicas

Não confundir módulo fiscal e fração mínima de parcelamento. Indivisão convencional pode admitir antecipação judicial por graves razões1320§3. Maior quinhão não exclui minoritário. Divisão física e venda de indivisível têm pressupostos e vias distintos; homologação no597§2.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100011 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
