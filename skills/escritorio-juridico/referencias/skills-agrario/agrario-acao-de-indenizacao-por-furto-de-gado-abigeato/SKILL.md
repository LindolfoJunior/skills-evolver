---
name: "agrario-acao-de-indenizacao-por-furto-de-gado-abigeato"
description: "Analisa reparação civil e recuperação judicial de animais subtraídos com identificação, direito, autoria/participação, destino e relação com processo penal, sem presunção de culpa ou dano moral automático. Use quando: Quando há subtração/desvio de animais e elementos para apurar responsáveis ou destino. BO, investigação ou entrada em frigorífico não equivalem a condenação ou solidariedade automática."
---

# 100025 — Ação de Indenização por Furto de Gado / Abigeato (Agrário)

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

Analisa reparação civil e recuperação judicial de animais subtraídos com identificação, direito, autoria/participação, destino e relação com processo penal, sem presunção de culpa ou dano moral automático.

## Quando usar

Quando há subtração/desvio de animais e elementos para apurar responsáveis ou destino. BO, investigação ou entrada em frigorífico não equivalem a condenação ou solidariedade automática.

## Prompt

Atue como advogado(a) de direito agrário, responsabilidade civil e processo civil. Leia documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente autor de dano, crime, culpa, produto, laudo, nexo, preço, lucro, consulta, prazo ou precedente. Separe fato comprovado, alegação e hipótese. Não colete material perigoso, invada local, apreenda animais, acione órgão, envie, negocie ou protocole por iniciativa própria. Entregue diagnóstico e minuta no alcance sustentado, com validação jurídica e técnica pertinente.

DADOS: cliente/direito/poderes, responsáveis alegados e vínculo/prova; data/modo/local da subtração, espécie/quantidade/identificação individual eestado; notas/contratos/marca/brincos/GTA/cadastros/rebanho; destino/localização/posse atual/abate/revenda e terceiros; BO/inquérito/processo/decisões e trânsito, apreensão/depositário/restituição; valores porcategoria/data, seguro/recuperações, perdas de produção, urgência e objetivo.

1. DIREITO/AUTORIA. CC186/927/935/942/944 e regras próprias: não chamar investigado de ladrão condenado nem exigir condenação penal para qualquer ação civil. Individualize conduta e participação doautor material, eventual receptador, transportador, comprador/frigorífico ou beneficiário no âmbito legal. Ausência deGTA ou pertencer a grupo econômico não torna todo estabelecimento corréu solidário porCC942; examine dever concreto, prova, causalidade e regime. Não afirmar crime de receptação só porque recebeu animal sem toda a documentação, nem presumir boa-fé pela nota isolada.

GTA é documento detrânsito/sanidade com dados de origem/destino/quantidade/finalidade; coteje notas, compra, identificação e cadastros, sem tratá-la como título civil incontestável de propriedade. SISBOV se relaciona àrastreabilidade bovina/bubalina no âmbito, não a todo gado de qualquer espécie ou rastreamento instantâneo deGPS; Sigef de imóveis rurais não é sistema deidentificação de rebanho. Sistemas/órgãos estaduais,federais e inspeção têm funções próprias; não inventar 'SIFAS', consulta feita, bloqueio automático ou poder do MAPA depolícia de furto.

2. PENAL/CIVIL E RECUPERAÇÃO. Independência doCC935 tem limites de decisões criminais sobre fato/autoria; examine espécie deabsolvição, arquivamento/suspensão e efeitos na via civil, sem bloqueio ou vinculação universais. Sentença penal condenatória transitada pode ser título judicialCPC515,VI, com legitimidade passiva/subjetiva, liquidação/valor mínimo e pressupostos próprios: não executar contra qualquer terceiro não abrangido. Assistência deacusação é atuação penal com requisitos/legitimidade, não pedido obrigatório no cível ou autorização para intervir automaticamente.

Se animais localizados, separe propriedade/posse, apreensão penal/depositário/restituição e tutela civil, evitando ordens conflitantes ou dupla satisfação. Tutela deurgência exige probabilidade/perigo e medida adequada; CPC301 e305–310 não tornam busca/apreensão antecedente obrigatória em todo caso ou licença para retirar gado por conta própria. Medida satisfativa deentrega,reivindicatória ou indenização pode exigir outra estrutura e terceiros/boa-fé. Animal jáalienado não é necessariamente irrecuperável, nem todo comprador é protegido/culpado sem análise; não prometer resultado.

3. PROVA E QUANTIFICAÇÃO. PROVA/VIA. Reconstrua evento, datas, lugar, direito atingido, conduta/atividade e participação de cada pessoa, fontes e hipóteses alternativas. BO, foto, relato, GTA, nota, mapa, meteorologia ou parecer unilateral não provam isoladamente tudo. Identifique autenticidade, origem, horário, cadeia de custódia técnica, amostragem, conservação, método e limitações. Profissional/laboratório precisa de habilitação e método adequados ao objeto; não presumir que qualquer credenciamento federal é obrigatório ou suficiente. Não inventar prazo laboratorial universal de24–48horas: preservação é urgente, mas janela depende de substância, amostra e método, com orientação técnica segura. Coteje produção antecipada de provaCPC381–383, perícia, exibição de registros e tutelaCPC300/301 conforme cabimento, sem confundir documentação com busca/apreensão ou concluir mérito pela produção antecipada.

Competência e rito dependem de partes, causa, pedido, território, valor e complexidade. Direito rural entre particulares não exige sempre vara agrária/ambiental nem antigo rito sumário doCPC1973. Juizado especial cível e Juizado daFazenda têm competências/restrições próprias, sem definir só pelo valor; presença de rio federal não torna todo dano individual JustiçaFederal automaticamente. Ação coletiva/dano moral coletivo exige legitimidade e objeto próprios, não pode ser inserido em qualquer ação individual. Verifique prescrição e termo pela natureza da pretensão, ciência/autoria e regime, sem usar imprescritibilidade da reparação ambiental difusa como prazo universal da indenização patrimonial individual.

DANOS/CÁLCULO. CC402–403/944 exige perda efetiva e lucro razoavelmente frustrado, com nexo, período e prova. Apure área/quantidade/estágio, produtividade histórica ajustada e perdas reais, preço regional/data/unidade e qualidade, custos efetivos, despesas evitadas, salvados, reposição e pagamentos/seguro. Receita bruta projetada não é lucro líquido. Não somar custo integral de lavoura/recomposição, preço integral do ativo, toda renda futura e recuperação do mesmo bem como se fossem danos independentes. TabelaCEPEA/Conab/leilão é referência a justificar, não preço oficial obrigatório nem prova de rendimento do cliente. Matrizes de genética e animais decria não se avaliam sempre só por arroba de abate. Custos de restauração/recuperação, dano emergente e lucros cessantes têm objetos/tempos diferentes. Dano moral não decorre automaticamente de prejuízo produtivo, furto ou perda de certificação; precisa de lesão juridicamente relevante e suporte, com regime próprio de pessoa física/jurídica e coletivo.

Juros e correção: Súmula54/STJ prevê marco do evento danoso em responsabilidade extracontratual no alcance; não fixa taxa de1%ao mês nem rege toda relação contratual. Confira natureza, datas, comando judicial, termos próprios da correção e regime material, inclusive CC389/406 alterados pela Lei14.905/2024 e metodologia oficial da taxa legal quando aplicável. Não somarSelic integral e outro índice para duplicar atualização, nem impor taxa/índice únicos a todos os períodos. Demonstre metodologia e valores verificáveis ou entregue estrutura vazia, sem cálculo fictício.

4. PEÇA/VALIDAÇÃO. Faça cronologia, mapa deanimais/documentos/destino e matriz envolvido/ato/prova/fundamento/efeito. Se apto, redija medida correta com juízo/partes/legitimidade/prazo, direito eevento comprováveis, relação com autos penais, nexo eperdas, cálculo sem duplicar valor recuperado/reposição/renda, prova e pedidos compatíveis derecuperação/tutela/indenização e eventual solidariedade sustentada. Confira indivíduo/lote, propriedade/posse, autoria/destino, decisões e depósito, réus/prazo/rito, valores ecategorias, causação e suporte de cada medida. Comlacuna essencial, diagnóstico e diligências/minuta condicionada, sem condenação, bloqueio ou recuperação certificados.

## Dicas

• GTA/SISBOV ajudam na prova, sem título incontestável ou localização por GPS automática.
• Investigado, receptador e frigorífico precisam departicipação/regime provados; não presumir solidariedade.
• Sentença penal transitada tem limites subjetivos e liquidação própria no cível.
• Recuperação e indenização precisam ser coordenadas, evitando pagar o mesmo animal duas vezes.
• Furto e prejuízo da atividade não geram dano moral ou lucro futuro automaticamente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100025 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
