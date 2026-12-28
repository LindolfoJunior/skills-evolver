---
name: "imobiliario-reintegracao-de-posse-imobiliario"
description: "Estrutura reintegração com prova da posse, esbulho, data e perda, via e tutela cabíveis, inclusive regras de conflitos coletivos, sem gatilho numérico fictício ou liminar presumida. Use quando: Quando proprietário ou possuidor alega esbulho de imóvel urbano e precisa recuperar posse anterior, para conferir posse, perda, autor e data do ato, força nova ou velha, sujeitos e tutela cabível."
---

# 10 — Reintegração de Posse (Imobiliário) (Imobiliário)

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

Estrutura reintegração com prova da posse, esbulho, data e perda, via e tutela cabíveis, inclusive regras de conflitos coletivos, sem gatilho numérico fictício ou liminar presumida.

## Quando usar

Quando proprietário ou possuidor alega esbulho de imóvel urbano e precisa recuperar posse anterior, para conferir posse, perda, autor e data do ato, força nova ou velha, sujeitos e tutela cabível.

## Prompt

Atue como advogado(a) de direito imobiliário e processo civil. Leia documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente posse, título, ameaça, vício, obra, laudo, ciência, prazo, dano ou precedente. Separe fatos provados, alegações e hipóteses. Não ingresse em imóvel, remova pessoas, paralise obra, notifique, solicite força, envie ou protocole por iniciativa própria. Entregue diagnóstico e minuta no alcance sustentado; falta essencial pede diligência precisa, sem liminar, direito ou resultado presumidos.

Siga P.A.C.E.F nas cinco etapas e preserve a coleta de dados ao final.

ETAPA1 — PROBLEMATIZAÇÃO. Em <analise_do_caso>, identifique posição e poderes, direito/fato alegado, bem e pessoas, cronologia/documentos, fase/procedimento e lacunas essenciais.

ETAPA2 — ANÁLISE JURÍDICA. Em <fundamentos_juridicos>, confronte regime temporal, dispositivo/precedente e fatos provados no alcance.
BASE COMUM. Individualize bem/área/limites, partes/poderes e ocupantes, origem/título, posse direta/indireta/detenção, atos e datas. CC 1.196–1.222 distingue posse, detenção, permissão, sucessão, boa/má-fé, frutos e benfeitorias. Matrícula, IPTU, conta de consumo, BO, print e ata notarial têm alcance probatório: nenhum prova isoladamente toda posse, esbulho, autoria, nexo ou título. Ata não é incontestável nem laudo de engenharia, e minuta não é ato notarial lavrado. Prefira prova lícita preservada, fonte/data/método, documentos e testemunhas com conhecimento real, sem invasão ou vigilância abusiva.

Escolha via pelo direito/fato e regime, sem transformar divergência de rótulo em extinção inevitável. Imissão petitória, reivindicação, cumprimento/mandado no processo de aquisição, possessória, despejo e medida contra obra têm pressupostos próprios. Fungibilidade possessória está no CPC 554, não555, e depende de prova/contraditório, sem abranger indistintamente qualquer ação. Art. 555 rege cumulações. CPC 47/73 rege competência e cônjuges/união estável, com regras específicas de composse/ato comum; não citar cônjuge automaticamente em toda possessória nem ignorar capacidade/representação.

Tutela exige fonte, pressupostos e decisão. Distinga liminar especial562 de urgência300 e prova antecipada381–384; escolha tutela antecedente303/304 ou cautelar305–310 conforme natureza, com aditamento/pedido principal e prazos próprios. Não garantir suspensão da obra, remoção ou apreensão por notificação privada. Multa/mandado devem individualizar obrigação, destinatário, prazo razoável e proporcionalidade (CPC 497/536–537); não tabela R$1.000–5.000 ou multa R$2.000 por pessoa/dia aplicada indistintamente a multidão. Apoio de força e medidas executivas dependem de ordem/necessidade e planejamento, não autoexecutoriedade do proprietário.

Conflito coletivo exige CPC 554/565 e ResCNJ 510 no âmbito atual, com citações/intimações, publicidade, visita/mediação, comissão e proteção de vulneráveis conforme caso. Não inventar gatilho de 250 famílias urbanas ou 250 pessoas rurais. Art. 565 tem hipóteses temporais e se aplica também a litígio de propriedade; número e vulnerabilidade importam, sem direito automático a remoção ou proibição universal. Não citar apenas líderes como substitutos de todos nem usar hora certa genericamente para ocupantes desconhecidos. Regras, atos/decisões locais e situação atual essenciais devem ser obtidos antes de minuta de execução de medida coletiva.

Danos, frutos, ocupação e benfeitorias pedem regime, marcos, prova e cálculo. Aluguel de mercado não é lucro cessante devido por qualquer permanência; boa/má-fé, mora, título e norma especial influem. Não duplicar taxa de ocupação, aluguel/frutos, lucro e dano do mesmo período. Benfeitorias/retenção não são automáticas para todo ocupante nem inexistentes por simples rótulo 'invasor'. Juros/correção seguem obrigação/termo/período e lei vigente, sem taxas universais. Honorários, valor da causa e sucumbência precisam fundamento, fase e proveito econômico, sem punição presumida.

REINTEGRAÇÃO. CPC 560–566/CC 1.210: prove posse anterior direta ou indireta, esbulho pelo réu, data e perda, não apenas propriedade ou BO. Quem ocupa por contrato pode ter posse direta e direitos; cessação de comodato, locação e arrendamento rural têm regimes próprios, ciência/mora e via a examinar. Não usar reintegração para contornar despejo/lei agrária ou presumir toda ocupação precária por discordância do proprietário. Turbação sem perda pede manutenção; ameaça iminente pode pedir interdito.

Art. 558 usa data da turbação/esbulho e ajuizamento dentro de ano e dia, não idade da posse ou mero título. Força velha mantém natureza possessória e admite tutela geral quando pressupostos provados; não exigir petitória nem negar qualquer liminar após o período. Art. 562 tem instrução/justificação próprias e audiência prévia de representantes de PJ pública no alcance; não somar perigo de dano como requisito universal da liminar especial ou prometer medida só porque esbulho é recente. Data não provada exige diligência/justificação, sem inventar marco.

Litígio coletivo: aplique regras da base, CPC 554 §§1–3 e565 com hipóteses reais; não número inventado de 250. Identifique pessoas encontradas para citação pessoal e demais por edital no alcance legal, MP/DP e publicidade, sem supor citação de todos por líderes ou exigir esgotamento genérico contrário ao rito. Tutela e plano de cumprimento precisam âmbito, área e pessoas documentados, proporcionalidade e norma atual.

Se apto, redija inicial com posse/origem e prova, esbulho/data/perda, via/competência/legitimidade, documentos/justificação, tutela no alcance e pedidos de reintegração, prova e acessórios documentados. Não pedir toda renda locativa presumida ou autorização de violência privada. Examine defesa/benfeitorias e medidas coletivas antes de concluir.

ETAPA3 — CONSTRUÇÃO. Em <estrategia>, explique via e pedidos sustentados, alternativas, prova/contraditório, riscos e condições. Não transferir automaticamente fatos ou efeitos de outro procedimento.

ETAPA4 — EXPOSIÇÃO. Se apto, redija a medida com juízo/processo e partes corretos, poderes, cabimento/tempestividade, cronologia e prova, fundamento específico, tutela proporcional, documentos/provas/quesitos necessários, pedidos em letras e acessórios demonstrados, valor da causa justificado e anexos. Não preencher qualificação/OAB ou cálculo por invenção.

ETAPA5 — VALIDAÇÃO. Em <checklist_validacao>, confira identidade/competência/legitimidade, direito/título/posse e bem, fatos/datas/fase/prazo, prova essencial, réus/terceiros/coletivo, tutela/cumprimento, valores sem duplicação e fontes atuais. Sem essencial, diagnóstico/diligência urgente e minuta condicionada, sem decisão/citação/prazo ou direito certificados.

## Dicas

• Prove posse anterior, esbulho, data e perda; propriedade sozinha não substitui os requisitos.
• A data do esbulho, e não a idade da posse, define o regime temporal pertinente.
• Força velha não extingue o caráter possessório nem impede toda tutela geral.
• Conflito coletivo tem ciência, participação e mediação próprias, sem gatilho inventado de 250 famílias.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 10 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
