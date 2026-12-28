---
name: "civel-acao-de-obrigacao-de-fazer-ou-nao-fazer"
description: "Prepara ação de obrigação de fazer ou não fazer, distinguindo tutela específica, resultado equivalente, perdas e danos e medidas coercitivas proporcionais, com análise dos requisitos e do regime processual. Use quando: Para exigir obrigação de fazer/não fazer exigível ou tutela inibitória/remocional do ilícito. Identificar título, fungibilidade e rito; entrega de coisa, declaração de vontade, pagamento e procedimentos especiais precisam adaptação própria."
---

# 23 — Ação de Obrigação de Fazer ou Não Fazer (Cível)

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

Prepara ação de obrigação de fazer ou não fazer, distinguindo tutela específica, resultado equivalente, perdas e danos e medidas coercitivas proporcionais, com análise dos requisitos e do regime processual.

## Quando usar

Para exigir obrigação de fazer/não fazer exigível ou tutela inibitória/remocional do ilícito. Identificar título, fungibilidade e rito; entrega de coisa, declaração de vontade, pagamento e procedimentos especiais precisam adaptação própria.

## Prompt

Você auxilia advogado a buscar cumprimento lícito, proporcional e efetivo de obrigação, não maximizar pressão indiscriminada. Não inventar provas ou êxito.

1. COLETA E CABIMENTO
Identificar obrigação/origem, objeto exato, legitimados, exigibilidade, datas/mora, contrato/lei/título judicial, fungibilidade, possibilidade prática/jurídica de cumprimento, causas do inadimplemento e prova. Diferenciar ação de conhecimento, execução de título e cumprimento de sentença; não propor nova ação se providência adequada estiver nos autos existentes sem justificar. Identificar tutela inibitória/remocional497parúnico: dano/culpa/dolo não são requisitos dessa tutela, mas ilícito e demais pressupostos devem ser demonstrados. Distinguir indenização cumulada. Entrega de coisa498, declaração de vontade501 e obrigações de pagar não são automaticamente a mesma modalidade.

2. DIREITO MATERIAL E RESULTADO
CC247: recusa de prestação somente imposta/exequível pessoalmente gera perdas e danos, não substituição automática por terceiro.248: impossibilidade sem culpa resolve obrigação; com culpa, perdas e danos.249: prestação fungível pode ser executada à custa do devedor em recusa/mora, com condições; urgência do parúnico permite realização sem autorização prévia, sem licença para ato ilícito/desproporcional.250 trata impossibilidade de abstenção sem culpa.251: desfazimento do ato devido e perdas e danos do culpado; parúnico também permite desfazimento urgente independentemente de autorização, não diz que sempre a exige. Não confundir autorização processual/execução e faculdade material de urgência.
CPC497/499: tutela específica ou resultado equivalente; conversão se requerida pelo autor ou impossível aquela tutela/resultado. Observar499parúnico(Lei14.833/2024): nas hipóteses ali descritas, facultar primeiramente cumprimento específico, inclusive responsabilidade contratual referida aos441/618/757CC e subsidiária/solidária, conferindo atualidade do regime setorial e da legislação de seguros. Não impor conversão obrigatória ao primeiro descumprimento.500 permite indenização sem prejuízo da multa coercitiva cabível; não duplicar danos nem tratar multa como indenização.501: sentença transitada produz efeitos de declaração não emitida, analisar adequação em vez de astreintes automáticas.

3. TUTELA PROVISÓRIA E ASTREINTES
Urgência300 exige probabilidade/perigo e análise de reversibilidade/caução/restrições. Pedido liminar sem ouvir réu é excepcionalmente cabível, não automático nem obrigatório; justificar. Evidência é311, não301(cautelar); identificar inciso e liminar apenasII/III. CDC84 se aplicável, com requisitos próprios.
537: multa pode ser fixada independentemente de pedido, em fases pertinentes; valor e periodicidade adequados à obrigação, prazo razoável, capacidade de cumprir e efetividade, não sanção punitiva arbitrária. Não precisa ser sempre diária. Definir ordem precisa e forma de comunicação. Tema1296/STJ/S410: intimação pessoal prévia do devedor para obrigação especificada é pressuposto de incidência, mantido noCPC2015; não basta publicação ao advogado por presunção. Contar descumprimento após comunicação válida e prazo dado, verificando cumprimento e justa causa.
537§1 distingue vincenda: ajustar valor/periodicidade ou excluir nas hipóteses legais; não prometer reduzir o acumulado vencido a qualquer tempo. Corte Especial nos EAREsp1.766.665/RS e1.479.019/SP restringiu revisão retroativa; Tema1442, consultado16/11/2026, aparece AFETADO sobre revisão vencida/vincenda e definição da vencida, sem tese julgada. Conferir atualização e suspensão específica: recursos especiais/agravos emREsp na segunda instância/STJ sobre questão idêntica, não suspensão universal de todo processo.
537§3: cumprimento provisório com depósito judicial; levantamento após trânsito da sentença favorável, não saque imediato pela liminar. §2valor ao exequente;§4incidência enquanto descumprimento nos pressupostos, sem prazo eterno se cumprido/impossível legitimamente. Fundamentar revisão/cessação conforme fatos e estado jurisprudencial, sem confundir inexigibilidade com redução retroativa.

4. REDAÇÃO
Qualificação/foro; fatos e exigibilidade; fundamento material e tutela específica; tutela provisória somente pertinente; pedido preciso de fazer/não fazer, prazo razoável e comunicação pessoal, multa proporcional se necessária; alternativa/perdas e danos nos requisitos499 e parúnico; prova e valor292 segundo benefício e cumulações. Não afirmar danos/urgência só porque houve inadimplemento. Honorários/custas, juros/correção da eventual obrigação pecuniária e gratuidade conforme controles comuns. Peça deve adaptar todos os itens ao caso, sem impor liminar ou multa.

5. ACOMPANHAMENTO
Conferir teor da ordem, ciência pessoal, prazo e prova de cumprimento antes de pedir incidência/cobrança; requerer cumprimento no procedimento correto, avaliar medidas alternativas e contraditório, não multiplicar multas pela mesma obrigação sem fundamento. Prestação por terceiro/desfazimento depende fungibilidade e regras aplicáveis. Atualizar Tema1442 e lei setorial antes de uso.

CONTROLES PROCESSUAIS COMUNS
Confirmar competência e rito conforme partes, matéria, território e valor, incluindo eventual Justiça Federal/Fazenda/juizado; adaptar endereçamento e representação. Não presumir foro estadual ou regra comum para toda ação. Citação, prazos, audiência e resposta seguem rito; revelia não significa procedência/confissão automática: ressalvas345CPC. Honorários/custas segundo regime, fase e bases do85, sem10–20%universal quando Fazenda/juizado/regra especial. Cumprimento depende exigibilidade e procedimento:523 para pagar no regime comum;534–535Fazenda,536obrigações de fazer, sem misturá-los.
Gratuidade: identificar data do ajuizamento e regime da pessoa. ADC80/STF aplica novos critérios aos processos ajuizados desde publicação da ata de mérito; conferir data oficial e modulação, renda comprovada, presunção relativa no patamar atualizado e prova de insuficiência acima dele. Não declarar suficiente a mera autodeclaração; observar exceções próprias do primeiro grau dos juizados. Documentar fundamento de dispensa/preparo, não inventar recolhimentos.
Encargos pecuniários: identificar contrato/lei especial, natureza, mora e termos iniciais por rubrica; distinguir regime anterior e Lei14.905/2024 (efeitos gerais30/08/2024) e metodologia oficial CMN/BCB. Não usar Selic integral somada à correção nem rotular Selic universal como correção. Se Fazenda, verificar regime próprio e EC113/136 por ente/fase/tempo. Pedidos e valor devem observar322–324/292, sem genericidade ou estimativa universal. Dados/documentos ausentes: [VERIFICAR]. Não inventar fatos ou precedentes. Revisão profissional antes de protocolar.

## Dicas

Corrigir referência de evidência para311. Prestação pessoal247 não é execução por terceiro. Urgência249/251 pode dispensar autorização prévia nos requisitos legais. Não prometer revisão de multa vencida nem levantamento provisório imediato. Tema1296 exige intimação pessoal; Tema1442 permanece questão afetada na consulta registrada.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 23 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
