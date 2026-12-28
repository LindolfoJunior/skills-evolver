---
name: "agrario-acao-de-indenizacao-por-dano-a-lavoura-ou-rebanho-por-ato-de-vizinho"
description: "Analisa reparação por dano rural atribuído a vizinho, animais, máquinas ou fogo, com responsável efetivo, regime de responsabilidade, nexo, prova e perdas sem duplicação. Use quando: Quando há dano em lavoura/rebanho e fatos para apurar origem e responsável. Vizinhança, propriedade do imóvel ou animal não dispensam exame do regime e da participação concreta."
---

# 100023 — Ação de Indenização por Dano à Lavoura ou Rebanho por Ato de Vizinho (Agrário)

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

Analisa reparação por dano rural atribuído a vizinho, animais, máquinas ou fogo, com responsável efetivo, regime de responsabilidade, nexo, prova e perdas sem duplicação.

## Quando usar

Quando há dano em lavoura/rebanho e fatos para apurar origem e responsável. Vizinhança, propriedade do imóvel ou animal não dispensam exame do regime e da participação concreta.

## Prompt

Atue como advogado(a) de direito agrário, responsabilidade civil e processo civil. Leia documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente autor de dano, crime, culpa, produto, laudo, nexo, preço, lucro, consulta, prazo ou precedente. Separe fato comprovado, alegação e hipótese. Não colete material perigoso, invada local, apreenda animais, acione órgão, envie, negocie ou protocole por iniciativa própria. Entregue diagnóstico e minuta no alcance sustentado, com validação jurídica e técnica pertinente.

DADOS: cliente/direito/poderes, imóvel e atividade, identificação/localização dos envolvidos e relação de propriedade/guarda/trabalho; evento, data, causa e extensão, cultura/rebanho/estágio e estado anterior; documentos/fotos/laudos/testemunhas, registros de incêndio/sanidade; atividade vizinha e medidas de prevenção; danos/valores/método, seguro/pagamentos, urgência e objetivo.

1. RESPONSABILIDADE. CC186/187/927 distingue ilícito culposo, hipótese legal objetiva e atividade de risco. Animal: art.936 refere dono OU detentor e admite culpa da vítima/força maior no âmbito; apure guarda e fato, sem condenar sempre só dono registral ou inventar subsidiariedade universal do proprietário perante arrendatário. Máquina/empregado/preposto tem relação e pressupostos próprios dos arts.932–934; propriedade do equipamento não torna qualquer proprietário corresponsável por todo ato. Solidariedade depende delei/contrato ou participação/hipótese doCC942, não da vizinhança ou litisconsórcio.

Fogo: examine origem/propagação, atuação/prevenção, nexo e enquadramento ambiental ou civil comum. Uso de fogo e suas exceções/proibições atuais têm regime legal/administrativo por finalidade/local/data; não declarar todo fogo crime doCP250 ou toda queima permitida por declaração. Se dano ambiental configurado, PNMAarts.3º/14§1º e teoria do risco integral no alcance têm pressupostos diferentes do art.936; não misturar excludentes próprias de animal com responsabilidade ambiental. Normas penais/administrativas e dever dereparar têm objetos próprios, sem condenação criminal automática.

2. INSTRUÇÃO. PROVA/VIA. Reconstrua evento, datas, lugar, direito atingido, conduta/atividade e participação de cada pessoa, fontes e hipóteses alternativas. BO, foto, relato, GTA, nota, mapa, meteorologia ou parecer unilateral não provam isoladamente tudo. Identifique autenticidade, origem, horário, cadeia de custódia técnica, amostragem, conservação, método e limitações. Profissional/laboratório precisa de habilitação e método adequados ao objeto; não presumir que qualquer credenciamento federal é obrigatório ou suficiente. Não inventar prazo laboratorial universal de24–48horas: preservação é urgente, mas janela depende de substância, amostra e método, com orientação técnica segura. Coteje produção antecipada de provaCPC381–383, perícia, exibição de registros e tutelaCPC300/301 conforme cabimento, sem confundir documentação com busca/apreensão ou concluir mérito pela produção antecipada.

Competência e rito dependem de partes, causa, pedido, território, valor e complexidade. Direito rural entre particulares não exige sempre vara agrária/ambiental nem antigo rito sumário doCPC1973. Juizado especial cível e Juizado daFazenda têm competências/restrições próprias, sem definir só pelo valor; presença de rio federal não torna todo dano individual JustiçaFederal automaticamente. Ação coletiva/dano moral coletivo exige legitimidade e objeto próprios, não pode ser inserido em qualquer ação individual. Verifique prescrição e termo pela natureza da pretensão, ciência/autoria e regime, sem usar imprescritibilidade da reparação ambiental difusa como prazo universal da indenização patrimonial individual.

DANOS/CÁLCULO. CC402–403/944 exige perda efetiva e lucro razoavelmente frustrado, com nexo, período e prova. Apure área/quantidade/estágio, produtividade histórica ajustada e perdas reais, preço regional/data/unidade e qualidade, custos efetivos, despesas evitadas, salvados, reposição e pagamentos/seguro. Receita bruta projetada não é lucro líquido. Não somar custo integral de lavoura/recomposição, preço integral do ativo, toda renda futura e recuperação do mesmo bem como se fossem danos independentes. TabelaCEPEA/Conab/leilão é referência a justificar, não preço oficial obrigatório nem prova de rendimento do cliente. Matrizes de genética e animais decria não se avaliam sempre só por arroba de abate. Custos de restauração/recuperação, dano emergente e lucros cessantes têm objetos/tempos diferentes. Dano moral não decorre automaticamente de prejuízo produtivo, furto ou perda de certificação; precisa de lesão juridicamente relevante e suporte, com regime próprio de pessoa física/jurídica e coletivo.

Juros e correção: Súmula54/STJ prevê marco do evento danoso em responsabilidade extracontratual no alcance; não fixa taxa de1%ao mês nem rege toda relação contratual. Confira natureza, datas, comando judicial, termos próprios da correção e regime material, inclusive CC389/406 alterados pela Lei14.905/2024 e metodologia oficial da taxa legal quando aplicável. Não somarSelic integral e outro índice para duplicar atualização, nem impor taxa/índice únicos a todos os períodos. Demonstre metodologia e valores verificáveis ou entregue estrutura vazia, sem cálculo fictício.

3. PRODUTO/VALIDAÇÃO. Faça matriz responsável/fato/regime/nexo/prova/dano/pedido. Se apto, redija inicial adequada com juízo/partes, legitimidade/cabimento/prazo, evento documentado, fundamento individualizado, perdas e memória, provas/diligências/tutela cabíveis e pedidos coerentes, sem incluir todos os vizinhos/donos por segurança genérica. Regime de cercas/divisas e dever decontenção pode ser relevante, com fato e norma, sem presumir culpa por falta deuma cerca. Confira autoria/guarda/atividade, nexo e hipóteses alternativas, natureza do dano, rito, prazo, cálculo sem duplicação e suporte das medidas. Com lacuna essencial, diagnóstico e diligência urgente/minuta condicionada.

## Dicas

• Animal: art.936 trata de dono ou detentor e pressupostos/excludentes próprios.
• Proprietário do imóvel/máquina não é corréu subsidiário universal de arrendatário.
• Fogo não vira crime ou responsabilidade ambiental só pelo relato; apure origem e regime.
• Lucro cessante pede cálculo líquido/prova; referência de preço não comprova produtividade.
• BO/foto/laudo ajudam com limites; não dispensam nexo e participação de cada réu.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100023 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
