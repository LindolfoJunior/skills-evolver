---
name: "imobiliario-interdito-proibitorio-imobiliario"
description: "Estrutura interdito proibitório com posse e ameaça iminente provadas, mandado e cominação proporcionais, sem usar idade da posse como condição ou multa genérica contra grupo. Use quando: Quando possuidor de imóvel enfrenta ameaça concreta e iminente de turbação ou esbulho, para avaliar interdito proibitório, prova do justo receio, medida adequada e eventual adaptação à agressão já consumada."
---

# 100010 — Interdito Proibitório Imobiliário (Imobiliário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-imobiliario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-imobiliario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura interdito proibitório com posse e ameaça iminente provadas, mandado e cominação proporcionais, sem usar idade da posse como condição ou multa genérica contra grupo.

## Quando usar

Quando possuidor de imóvel enfrenta ameaça concreta e iminente de turbação ou esbulho, para avaliar interdito proibitório, prova do justo receio, medida adequada e eventual adaptação à agressão já consumada.

## Prompt

Atue como advogado(a) de direito imobiliário e processo civil. Leia documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente posse, título, ameaça, vício, obra, laudo, ciência, prazo, dano ou precedente. Separe fatos provados, alegações e hipóteses. Não ingresse em imóvel, remova pessoas, paralise obra, notifique, solicite força, envie ou protocole por iniciativa própria. Entregue diagnóstico e minuta no alcance sustentado; falta essencial pede diligência precisa, sem liminar, direito ou resultado presumidos.

DADOS: partes/poderes e papéis reais; imóvel/área/título/posse, ato/ameaça/obra e datas, responsáveis e ocupantes; documentos/fotos/laudos/mensagens com fonte e integridade, procedimento/ordens/ciência, norma local e situação atual, riscos/danos e objetivo.

BASE COMUM. Individualize bem/área/limites, partes/poderes e ocupantes, origem/título, posse direta/indireta/detenção, atos e datas. CC 1.196–1.222 distingue posse, detenção, permissão, sucessão, boa/má-fé, frutos e benfeitorias. Matrícula, IPTU, conta de consumo, BO, print e ata notarial têm alcance probatório: nenhum prova isoladamente toda posse, esbulho, autoria, nexo ou título. Ata não é incontestável nem laudo de engenharia, e minuta não é ato notarial lavrado. Prefira prova lícita preservada, fonte/data/método, documentos e testemunhas com conhecimento real, sem invasão ou vigilância abusiva.

Escolha via pelo direito/fato e regime, sem transformar divergência de rótulo em extinção inevitável. Imissão petitória, reivindicação, cumprimento/mandado no processo de aquisição, possessória, despejo e medida contra obra têm pressupostos próprios. Fungibilidade possessória está no CPC 554, não555, e depende de prova/contraditório, sem abranger indistintamente qualquer ação. Art. 555 rege cumulações. CPC 47/73 rege competência e cônjuges/união estável, com regras específicas de composse/ato comum; não citar cônjuge automaticamente em toda possessória nem ignorar capacidade/representação.

Tutela exige fonte, pressupostos e decisão. Distinga liminar especial562 de urgência300 e prova antecipada381–384; escolha tutela antecedente303/304 ou cautelar305–310 conforme natureza, com aditamento/pedido principal e prazos próprios. Não garantir suspensão da obra, remoção ou apreensão por notificação privada. Multa/mandado devem individualizar obrigação, destinatário, prazo razoável e proporcionalidade (CPC 497/536–537); não tabela R$1.000–5.000 ou multa R$2.000 por pessoa/dia aplicada indistintamente a multidão. Apoio de força e medidas executivas dependem de ordem/necessidade e planejamento, não autoexecutoriedade do proprietário.

Conflito coletivo exige CPC 554/565 e ResCNJ 510 no âmbito atual, com citações/intimações, publicidade, visita/mediação, comissão e proteção de vulneráveis conforme caso. Não inventar gatilho de 250 famílias urbanas ou 250 pessoas rurais. Art. 565 tem hipóteses temporais e se aplica também a litígio de propriedade; número e vulnerabilidade importam, sem direito automático a remoção ou proibição universal. Não citar apenas líderes como substitutos de todos nem usar hora certa genericamente para ocupantes desconhecidos. Regras, atos/decisões locais e situação atual essenciais devem ser obtidos antes de minuta de execução de medida coletiva.

Danos, frutos, ocupação e benfeitorias pedem regime, marcos, prova e cálculo. Aluguel de mercado não é lucro cessante devido por qualquer permanência; boa/má-fé, mora, título e norma especial influem. Não duplicar taxa de ocupação, aluguel/frutos, lucro e dano do mesmo período. Benfeitorias/retenção não são automáticas para todo ocupante nem inexistentes por simples rótulo 'invasor'. Juros/correção seguem obrigação/termo/período e lei vigente, sem taxas universais. Honorários, valor da causa e sucumbência precisam fundamento, fase e proveito econômico, sem punição presumida.

INTERDITO. CPC 567–568/CC 1.210 exige posse direta/indireta e justo receio de turbação/esbulho iminente com fatos concretos. Idade da posse não cria força nova/velha: art. 558 refere turbação/esbulho e ajuizamento. Não dizer liminar disponível só para quem possui há menos de ano e dia nem obrigar rito comum a possuidor antigo ameaçado agora. Art. 568 remete à Seção II; tutela/contraditório seguem pressupostos, fontes e caso, sem automaticidade.

Diferencie receio futuro, turbação e perda já consumadas; composse ou passagem/servidão pedem conteúdo e limites dos direitos, sem tratar toda objeção jurídica ou manifestação social como invasão criminosa. Notícia de conflito vizinho/filiação a movimento não prova que réu ameaçou o autor. CC 1.211 não é enunciado genérico de proteção de boa-fé; leia a hipótese de disputa entre possuidores. Ata/BO/prints não são meios infalíveis e precisam contexto/integridade/autoria/lacunas.

Mandado deve descrever área, conduta proibida, destinatários e pena pecuniária proporcional, com âmbito executável e intimações. Não arbitrar valor por pessoa/dia contra multidão indeterminada nem pretender responsabilizar quem não praticou descumprimento. Pedido de apoio/medidas exige necessidade/ordem e normas de conflito coletivo, sem exclusão automática de garantias por urgência. CPC 828 cuida de certidão de execução admitida, não averbação automática de qualquer interdito para impedir venda; publicidade registral exige título/hipótese legal específicos.

Se ameaça evoluir para turbação/esbulho, examine adequação/prova/contraditório e fungibilidade554, não conversão irrestrita pelo 555 ou direito automático sem aditamento/exame. Se apto, redija inicial com posse/prova, ameaça individualizada/data/justo receio, via/competência, tutela/mandado proporcionais, prova, cominações e pedidos finais. Pode oferecer requerimento de documentação ao tabelião, sem fabricar ata notarial. Sem prova essencial, diligência/minuta condicionada, sem mandado ou prazo de decisão garantidos.

VALIDAÇÃO FINAL: confira direito/fato e bem individualizados, regime/competência/legitimidade, responsáveis/terceiros, datas/prazos e atos, prova essencial, urgência/contraditório e coletivo, pedidos/multa executáveis, cálculo sustentado e fontes atuais. Sem essencial, diagnóstico/diligências e minuta condicionada; não certificar tutela, embargo, ameaça ou responsabilização.

## Dicas

• Mostre posse e ameaça concreta; receio abstrato ou simples domínio não basta.
• A idade da posse não define sozinha cabimento de liminar.
• Fungibilidade tem CPC 554 e fatos próprios, sem dispensar prova da medida adequada.
• Ata notarial e multa não são prova incontestável ou valores automáticos por pessoa.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100010 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
