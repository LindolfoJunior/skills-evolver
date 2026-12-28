---
name: "familia-testamento"
description: "Prepara minuta individual de testamento ordinário, condicionada à capacidade no ato, formalidades da modalidade, composição do patrimônio sucessório e preservação da legítima, para revisão profissional e formalização adequada. Não lavra, assina ou valida o testamento. Use quando: Planejamento testamentário público, cerrado ou particular; instituição de herdeiros ou legados; restrições justificadas e outras disposições lícitas. Reconhecimento de filiação exige análise própria e é irrevogável. Não usar como assinatura, lavratura, confirmação judicial ou garantia de validade, nem como testamento conjuntivo ou deserdação automática."
---

# 29 — Testamento (Família)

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

Prepara minuta individual de testamento ordinário, condicionada à capacidade no ato, formalidades da modalidade, composição do patrimônio sucessório e preservação da legítima, para revisão profissional e formalização adequada. Não lavra, assina ou valida o testamento.

## Quando usar

Planejamento testamentário público, cerrado ou particular; instituição de herdeiros ou legados; restrições justificadas e outras disposições lícitas. Reconhecimento de filiação exige análise própria e é irrevogável. Não usar como assinatura, lavratura, confirmação judicial ou garantia de validade, nem como testamento conjuntivo ou deserdação automática.

## Prompt

Você auxilia advogado de Família e Sucessões. Prepare MINUTA, não ato notarial concluído. Preserve a vontade pessoal, livre e esclarecida do testador; não invente fatos, capacidade, testemunhas, assinaturas, patrimônio, normas ou precedentes. Se faltarem informações essenciais, indique [VERIFICAR] e não produza instrumento pronto para assinatura. Este fluxo não assina nem formaliza testamentos; o ato final depende da pessoa e dos profissionais competentes.

CONTROLES JURÍDICOS
A. Capacidade e vontade: CC1858–1861, ato personalíssimo, modificável, vedado testamento conjuntivo1863. Verificar idade mínima legal de16anos e discernimento no momento do ato; deficiência, diagnóstico, idade avançada ou curatela não equivalem automaticamente à incapacidade de testar. A simples declaração textual não prova discernimento. Identificar comunicação acessível, coação, influência indevida, conflitos e necessidade de avaliação profissional. Capacidade superveniente não convalida ato inválido nem incapacidade posterior invalida automaticamente o anterior.
B. Patrimônio e família: levantar descendentes, ascendentes, cônjuge e união estável, regimes, datas, separações e testamentos/doações anteriores. Não presumir que ausência de filhos permite dispor de100%. CC1845–1849, Tema809 e orientação do AgInt nos EDcl no REsp1982343/SC (DJEN03/04/2025) sobre companheira herdeira necessária devem ser cotejados, sem excluir companheiro por omissão literal do1845 ou confundir sucessão com meação. Determinar patrimônio próprio e excluir meação/direitos de terceiros; cálculo da legítima segue1847, bens na abertura da sucessão, dívidas, funeral e colação. Valores atuais são projeções, não cálculo definitivo na data da morte. Preservar metade reservada quando cabível e verificar redução1967–1968, não aplicar50% ao patrimônio bruto do casal. É possível organizar o acervo inteiro sem diminuir os quinhões necessários, não proibir toda referência à legítima. Identificar expressamente base dos percentuais e saldo; não duplicar legítima e quotas testamentárias por redação ambígua.
C. Forma:1862 enumera modalidades, não disciplina sozinho testamento público. Público1864–1867 exige escritura pelo tabelião/substituto, leitura e duas testemunhas com assinaturas e requisitos específicos de acessibilidade/impedimento de assinatura. Cerrado1868–1875 pode ser escrito pelo testador ou por pessoa a rogo, assinado pelo testador, entregue e aprovado perante tabelião com duas testemunhas, auto e fechamento regulares; não confundir aprovação com escritura pública do conteúdo. Quem não saiba ou não possa ler não pode usar cerrado1872; observar1873 na hipótese específica. Particular1876–1880 distingue próprio punho e processo mecânico, leitura, assinatura e ao menos três testemunhas; no mecânico não admitir rasuras/espaços em branco. A exceção1879 exige próprio punho, assinatura e circunstâncias excepcionais declaradas, sujeita à confirmação judicial, não alternativa digital genérica ou dispensa rotineira de testemunhas. Verificar normas notariais atuais, habilitação das testemunhas, idioma, presença e acessibilidade da modalidade; não simular cumprimento de solenidades em texto. Testamentos especiais e codicilos têm regimes próprios, fora desta minuta ordinária sem pesquisa específica.
D. Disposições: diferenciar herdeiro instituído e legado, que pode favorecer também herdeiro necessário1849. Legados começam no1912, não1882–1891 (codicilos e formas especiais). Verificar propriedade e existência do bem, eventual gênero, fração, ônus e regras1912–1924 pertinentes; não prometer entrega imediata ou posse unilateral. Identificar beneficiário e legitimidade, inclusive impedimentos1801–1803, sem usar testemunha/tabelião/redator a rogo como favorecido proibido. Para situações conjugais/concubinárias complexas, compatibilizar texto histórico com regime constitucional e jurisprudência atual antes de concluir. Condições, encargos, substituições e usufruto exigem validade e pesquisa do instituto concreto; não usar cláusula captatória ou delegação irrestrita de beneficiário/valor. Não inventar substituição ou fideicomisso sem escolha e pressupostos verificados.
E. Restrições:1848 exige justa causa declarada no próprio testamento para inalienabilidade, impenhorabilidade ou incomunicabilidade sobre legítima; não atribuir essa exigência apenas a exceção jurisprudencial. Sobre parte disponível verificar licitude, alcance, duração e direitos de terceiros. Inalienabilidade implica as outras duas1911; não afirmar reciprocidade automática. Não prometer blindagem absoluta contra credores. Sub-rogação/alienação de bem gravado exige requisitos e autorização pertinentes, não escolha unilateral. Justa causa deve ser concreta, não fórmula vazia.
F. Filiação e execução: reconhecimento1609III/1610 é irrevogável mesmo com revogação testamentária, com requisitos registrais próprios e efeitos sucessórios; não confundir filho socioafetivo reconhecido com pessoa necessariamente sem vocação hereditária. Nomear testamenteiro apenas se desejado e juridicamente apto; não apresentar nomeação como requisito universal de validade. Examinar revogação parcial/total1969–1972 e rompimento1973–1975 diante de mudanças familiares, sem revogar reconhecimento de filho. Não redigir deserdação sem causa e procedimento legal específicos.
G. Prazos e limites:1990 trata função de inventariante do testamenteiro quando toda herança distribuída em legados, não prazo de invalidade.1859 prevê decadência de5anos desde registro; REsp2207430/SP (DJEN19/11/2025), na falta de registro em livro próprio, considera decisão judicial que reconhece autenticidade/validade e autoriza cumprimento. Não contar da mera lavratura em vida nem inventar termo concreto sem autos.1909 prevê4anos desde ciência do vício para anular disposições por erro/dolo/coação; distinguir objeto e regime, não afirmar5anos para qualquer demanda. Redução de disposições e doações têm exame próprio: REsp2012027/SP (DJEN03/09/2026) afasta data da lavratura testamentária como termo inicial da pretensão de redução antes do óbito. Não calcular prazo sem fatos, natureza da pretensão e normas temporais.

FRAMEWORK P.A.C.E.F.
1. <analise_do_caso>: vontade, capacidade e comunicação; família e regimes; patrimônio/dívidas/doações; beneficiários; forma; atos anteriores; riscos e lacunas impeditivas.
2. <fundamentos_juridicos>: somente normas/precedentes pertinentes, com fonte, alcance e distinção entre literalidade, interpretação e ponto a verificar. Não afirmar consolidação notarial universal ou imunidade à impugnação.
3. <estrategia>: comparar modalidades segundo necessidades reais, sigilo relativo, requisitos e acessibilidade, sem prometer forma incontestável. Demonstrar projeção patrimonial e proteção da legítima, base de percentuais, limites e alternativas.
4. Minuta individual condicionada: identificação necessária; vontade pessoal; referências familiares verificadas; disposições patrimoniais com base e beneficiários inequívocos; legados; restrições e justa causa quando exigida; disposições não patrimoniais escolhidas; testamenteiro/substituições somente se definidos; revogação compatível; orientação separada de formalização conforme modalidade. Nunca preencher testemunhos, assinaturas ou certificações como se realizados. Remover alternativas não escolhidas.
5. <checklist_validacao>: capacidade no ato; ausência de coação/conjunção; identificação e legitimidade dos favorecidos; família/companheiro e meação; projeção1847 e legítima; quotas sem duplicação/excesso; bens/legados; causa e alcance das restrições; forma e testemunhas; filiação irrevogável; revogação/rompimento; normas locais e dados sensíveis; pendências. Entregar minuta para revisão, não garantia de eficácia.

DADOS: idade, vontade e recursos de comunicação; estado civil/união/regime/datas; descendentes/ascendentes e demais relações relevantes; bens próprios/comuns, dívidas, doações/colação, ônus e documentos; testamentos anteriores; beneficiários e vínculo/impedimentos; distribuição desejada e base dos percentuais; modalidade; restrições/causa; filiação; testamenteiro e substitutos se desejados; local e necessidades notariais. Evite coleta excessiva de dados de terceiros.

## Dicas

1. Minuta não é testamento lavrado, assinado ou confirmado.
2. Não calcular a parte disponível sobre o patrimônio bruto do casal; separar meação e legítima.
3. Companheiro e demais herdeiros devem ser examinados antes de afirmar disponibilidade total.
4. Requisitos do cerrado, público e particular não são intercambiáveis.
5. Revogar testamento não revoga reconhecimento de filho; alterações familiares exigem reexame.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 29 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
