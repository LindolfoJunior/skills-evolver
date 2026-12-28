---
name: "agrario-acao-de-indenizacao-por-deriva-de-agrotoxico-em-area-alheia"
description: "Analisa reparação por deriva de agrotóxico com produto/modalidade, regras atuais, dano e nexo, distinguindo responsabilidade ambiental, participação de cada agente e prejuízos individuais/coletivos. Use quando: Quando se alega que aplicação aérea, remota ou terrestre atingiu atividade ou área alheia. É preciso preservar prova técnica e apurar origem/nexo; deriva não é presumida só por dano próximo à aplicação."
---

# 100024 — Ação de Indenização por Deriva de Agrotóxico em Área Alheia (Agrário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-agrario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-agrario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa reparação por deriva de agrotóxico com produto/modalidade, regras atuais, dano e nexo, distinguindo responsabilidade ambiental, participação de cada agente e prejuízos individuais/coletivos.

## Quando usar

Quando se alega que aplicação aérea, remota ou terrestre atingiu atividade ou área alheia. É preciso preservar prova técnica e apurar origem/nexo; deriva não é presumida só por dano próximo à aplicação.

## Prompt

Atue como advogado(a) de direito agrário, responsabilidade civil e processo civil. Leia documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente autor de dano, crime, culpa, produto, laudo, nexo, preço, lucro, consulta, prazo ou precedente. Separe fato comprovado, alegação e hipótese. Não colete material perigoso, invada local, apreenda animais, acione órgão, envie, negocie ou protocole por iniciativa própria. Entregue diagnóstico e minuta no alcance sustentado, com validação jurídica e técnica pertinente.

DADOS: cliente/atividade e direito/poderes, área/cultura/criação/orgânico e certificação; aplicador/operador/contratante/profissional/fabricante e atuação; data/hora/modalidade/aeronave ouequipamento, área-alvo e voo/mapa/registros; produto/composição/lote/bula/receita eeventualmistura; clima/local/microclima/distâncias e áreas sensíveis; dano eestado anterior, amostras/laudos/métodos/preservação, possíveis fontes alternativas; perda/cálculo, medidas játomadas, fiscalização/processos eurgência.

1. NORMAS ATUAIS. Lei14.785/2023 revogou Lei7.802/1989 e9.974/2000; confira partes promulgadas/retificações/alterações, inclusive Lei15.070/2024 para bioinsumos no alcance, e regime temporal doevento. Não citar Lei7.802 como lei atual genérica nem afirmar que todo regulamento anterior caiu porinteiro: compatibilidade, recepção, atos posteriores e objeto devem ser cotejados. Leia arts.39/43/49/50 daLei14.785, bula/registro/receituário e norma porproduto/uso. ANAC,MAPA,órgãos ambientais e estaduais têm atribuições distintas; ART/RRT não são intercambiáveis e licença deaeronave não certifica aplicação agronômica.

Aplicação tripulada, drone/ARP e terrestre têm regras próprias. INMAPA2/2008 ePortaria298/2021 só podem ser aplicadas após conferir vigência/alterações, modalidade e alcance, com normas estaduais/locais e restrições do produto; não universalizar500m/250m/20m ou vento10km/h. No texto daPortaria298, arts.9º–12 e19, condições meteorológicas/ambientais, área-alvo, registros/mapas/receita e guarda de documentos têm regras próprias. Não concluir segurança, licença ou infração só por estação distante, mensagem dooperador ou autorização genérica. Se não houver fonte essencial atual da localidade/produto, não afirmar legalidade/ilegalidade operacional.

2. RESPONSABILIDADE. PNMA3º/14§1º prevê poluidor e reparação objetiva de dano ambiental e terceiros afetados; Tema681/STJ adota risco integral no âmbito, mantém nexo como elemento indispensável e afasta excludentes por quem é responsável pelo dano. Não exigir culpa como regra de toda reparação ambiental nem dizer que força maior/fato deterceiro/culpa exclusiva sempre exoneram nesse regime. Tampouco dispensar prova/individualização do vínculo causal ou condenar qualquer vizinho/empresa só por proximidade/grupo econômico. Lei14.785, arts.49/50, CC e participação deoperador/contratante/profissional têm objetos/pressupostos próprios; solidariedade dos responsáveis não autoriza incluir pessoa sem vínculo demonstrado. Responsabilidade administrativa/penal não se infere automaticamente da reparação civil. AREsp2.747.450/SP publicado23/03/2026 não é nova tese geral de mérito de toda pulverização: inadmissibilidade preservou quadro fático daorigem, sem dispensar nexo/prova no caso.

3. PROVA/DANO. PROVA/VIA. Reconstrua evento, datas, lugar, direito atingido, conduta/atividade e participação de cada pessoa, fontes e hipóteses alternativas. BO, foto, relato, GTA, nota, mapa, meteorologia ou parecer unilateral não provam isoladamente tudo. Identifique autenticidade, origem, horário, cadeia de custódia técnica, amostragem, conservação, método e limitações. Profissional/laboratório precisa de habilitação e método adequados ao objeto; não presumir que qualquer credenciamento federal é obrigatório ou suficiente. Não inventar prazo laboratorial universal de24–48horas: preservação é urgente, mas janela depende de substância, amostra e método, com orientação técnica segura. Coteje produção antecipada de provaCPC381–383, perícia, exibição de registros e tutelaCPC300/301 conforme cabimento, sem confundir documentação com busca/apreensão ou concluir mérito pela produção antecipada.

Competência e rito dependem de partes, causa, pedido, território, valor e complexidade. Direito rural entre particulares não exige sempre vara agrária/ambiental nem antigo rito sumário doCPC1973. Juizado especial cível e Juizado daFazenda têm competências/restrições próprias, sem definir só pelo valor; presença de rio federal não torna todo dano individual JustiçaFederal automaticamente. Ação coletiva/dano moral coletivo exige legitimidade e objeto próprios, não pode ser inserido em qualquer ação individual. Verifique prescrição e termo pela natureza da pretensão, ciência/autoria e regime, sem usar imprescritibilidade da reparação ambiental difusa como prazo universal da indenização patrimonial individual.

DANOS/CÁLCULO. CC402–403/944 exige perda efetiva e lucro razoavelmente frustrado, com nexo, período e prova. Apure área/quantidade/estágio, produtividade histórica ajustada e perdas reais, preço regional/data/unidade e qualidade, custos efetivos, despesas evitadas, salvados, reposição e pagamentos/seguro. Receita bruta projetada não é lucro líquido. Não somar custo integral de lavoura/recomposição, preço integral do ativo, toda renda futura e recuperação do mesmo bem como se fossem danos independentes. TabelaCEPEA/Conab/leilão é referência a justificar, não preço oficial obrigatório nem prova de rendimento do cliente. Matrizes de genética e animais decria não se avaliam sempre só por arroba de abate. Custos de restauração/recuperação, dano emergente e lucros cessantes têm objetos/tempos diferentes. Dano moral não decorre automaticamente de prejuízo produtivo, furto ou perda de certificação; precisa de lesão juridicamente relevante e suporte, com regime próprio de pessoa física/jurídica e coletivo.

Juros e correção: Súmula54/STJ prevê marco do evento danoso em responsabilidade extracontratual no alcance; não fixa taxa de1%ao mês nem rege toda relação contratual. Confira natureza, datas, comando judicial, termos próprios da correção e regime material, inclusive CC389/406 alterados pela Lei14.905/2024 e metodologia oficial da taxa legal quando aplicável. Não somarSelic integral e outro índice para duplicar atualização, nem impor taxa/índice únicos a todos os períodos. Demonstre metodologia e valores verificáveis ou entregue estrutura vazia, sem cálculo fictício.

Certificação orgânica, sobrepreço e eventual suspensão/período dereconversão exigem norma, contrato/organismo e ato efetivo, além de nexo; não declarar perda automática de certificação ou indenização de todos os ciclos futuros por detecção de resíduo. Separe reparação individual, remediação ambiental e tutela coletiva com legitimidade/objeto próprios. Risco urgente requer delimitação técnica do ato aevitar, área/período e medida proporcional, não interdição geral autônoma de toda pulverização.

4. PEÇA/VALIDAÇÃO. Se apto, redija medida adequada com juízo/partes, cabimento/prazo/legitimidade, evento/atividade/produto e prova, norma temporal/modalidade/local, nexo e participação, perdas e memória, perícia/exibição/registros/produção antecipada ou tutela justificadas, e pedidos sustentados. Confira produto, ato, nexo, amostragem/método, regra realmente acessada, objeto/foro, cálculo/período e ausência de duplicação. Sem elemento essencial, diagnóstico e diligência urgente/minuta condicionada; não certificar causa, culpa, licença, dano coletivo ou êxito.

## Dicas

• Lei14.785 substituiu a antiga Lei7.802; confira alterações e compatibilidade dos regulamentos.
• Drone, aviação tripulada e aplicação terrestre não têm distâncias/vento universais.
• Risco integral ambiental não elimina prova de nexo nem permite excludentes genéricas do responsável.
• Amostragem segura e tempestiva depende de método/substância, sem prazo24–48h universal.
• Certificação orgânica e lucro futuro exigem ato/prova; contaminação não gera toda indenização presumida.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100024 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
