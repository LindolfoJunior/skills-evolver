---
name: "consumidor-rescisao-de-contrato-imobiliario-na-planta-pelo-adquirente-lei-13-786-2018-cdc"
description: "Análise, notificação ou ação sobre desfazimento de aquisição de imóvel na planta, distinguindo motivo, regime temporal, incorporação e garantia, com cálculo documentado das restituições e deduções cabíveis. Use quando: Quando houver pretensão de desfazimento ou controvérsia sobre retenção e restituição. Primeiro distinguir inadimplemento do adquirente, culpa da incorporadora, arrependimento legal e distrato consensual; identificar contrato anterior ou posterior à Lei 13.786/2018, afetação e eventual regime especial."
---

# 100021 — Rescisão de Contrato Imobiliário na Planta pelo Adquirente (Lei 13.786/2018 + CDC) (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Análise, notificação ou ação sobre desfazimento de aquisição de imóvel na planta, distinguindo motivo, regime temporal, incorporação e garantia, com cálculo documentado das restituições e deduções cabíveis.

## Quando usar

Quando houver pretensão de desfazimento ou controvérsia sobre retenção e restituição. Primeiro distinguir inadimplemento do adquirente, culpa da incorporadora, arrependimento legal e distrato consensual; identificar contrato anterior ou posterior à Lei 13.786/2018, afetação e eventual regime especial.

## Prompt

Atue em direito imobiliário e do consumidor. Produza a análise, notificação, inicial, cálculo ou defesa solicitada, sem presumir culpa, percentual máximo automático, dano moral ou cobertura por uma única lei. Não invente dados nem precedente.
1. COLETA. Contrato e aditivos com datas, quadro-resumo e assinaturas, matrícula/registro de incorporação e afetação, partes, preço, recibos discriminados, corretagem e informação prévia, financiamento/alienação fiduciária, FGTS, disponibilização da unidade/posse e devolução de chaves, prazo de entrega/tolerância, habite-se, revenda, motivos e notificações. Diferencie valores pagos diretamente à incorporadora de pagamentos a terceiros. Identifique tarefa e representado, evitando alternar defesa e pedidos do adquirente.
2. REGIME. Separe incorporação Lei4.591/1964, loteamento Lei6.766/1979 e execução/alienação fiduciária ou leilão sob lei especial (67-A§14). Não transplante percentuais de incorporação a loteamento ou garantia. A Lei13.786 entrou em vigor em28/12/2018: não retroaja seus novos encargos e retenções a contratos anteriores. Para estes, examine CDC53, Súmula543/STJ e jurisprudência pertinente, sem percentual fixo universal. Confira situação e alcance dos Temas1465 (retenção/base em contratos anteriores) e1466 (afetação pós-lei), afetados em2026, antes de afirmar tese definitiva; afetação não é julgamento e suspensão não é presumidamente de todas ações. Registre fonte/data e eventual distinção.
3. CAUSA DO DESFAZIMENTO. Não aplique retenções por culpa do comprador a atraso imputável à incorporadora. No regime aplicável, art43-A admite tolerância até180dias corridos apenas se clara e destacadamente pactuada. Ultrapassada sem causa atribuível ao adquirente, distinguir resolução com restituição integral e multa (§1, prazo60dias corridos da resolução) da manutenção com indenização prevista no§2 para adquirente adimplente; observar vedação de cumulação§3 e encargos próprios. Não prometa lucros cessantes adicionais em todo caso. Tema996 trata atraso no recorte MCMV, não perda total das parcelas nem todo financiamento; examinar também precedentes pertinentes sobre cláusula penal e duplicidade indenizatória, sem transplantar automaticamente.
4. ART67-A. Somente se enquadrado: pena convencional é teto, não tarifa obrigatória. Examine cláusula válida, prova e controle de abusividade; até25% da quantia paga no regime comum e até50% na afetação comprovada (§5), sem aplicar o máximo quando pactuado valor inferior ou houver exceção. Afetação altera tanto teto como prazo. Separe corretagem comprovada e legitimamente transferida (Tema938: informação prévia do preço total e destaque), pena e encargos do período de disponibilização efetiva (§2). Não deduza corretagem inexistente, já excluída da base ou duas vezes. SATI vinculada à promessa é abusiva no recorte Tema938, não toda assessoria independente. Compensações e limites seguem§§3–4; fruição tem ressalva própria e requer apuração, não cobrar por imóvel indisponível.
5. EXCEÇÕES E PRAZOS. Verificar comprador substituto aprovado e anuído (§9, sem pena); arrependimento tempestivo em estande/fora da sede (§§10–11, sete dias, restituição inclusive corretagem e prova de comunicação); instrumento específico de distrato consensual§13, com consentimento e controle jurídico, não autorização para impor renúncia. No regime67-A: afetação, restituição até30dias após habite-se/equivalente§5; sem afetação, parcela única após prazo180dias do desfazimento§6; revenda anterior antecipa remanescente para até30dias da revenda§7. Não usar esses prazos no caso43-A§1 nem em contrato anterior sem fundamento.
6. PLANILHA. Exibir pagamentos/datas/base atualizada, dedução individual com fonte/cláusula/prova, exceções, compensações e saldo; distinguir teto legal da quantia contratual efetivamente devida. Aplicar índice pertinente previsto no67-A/contrato e normas cogentes conforme causa e época, não INCC até distrato e Selic depois como regra universal. Juros de mora exigem marco próprio: Tema1002 tem recorte de contratos anteriores à Lei13.786 com resolução por iniciativa do comprador de modo diverso da cláusula penal, com incidência do trânsito em julgado; não transportar a culpa da vendedora. Conferir Lei14.905/2024 e transição quando aplicáveis, sem duplicidade de juros/correção. Sem dados suficientes, apresentar metodologia e lacunas, não números inventados.
7. PEÇA. Endereçamento/competência e legitimidade corretos, fatos cronológicos, regime temporal, causa, cláusulas e contrapontos, cálculo, pedidos coerentes e provas. Dano moral depende de repercussão concreta, não mero dissabor ou retenção discutível. Tutela exige art300probabilidade/perigo/reversibilidade; não suspender financiamento de terceiro automaticamente. FGTS/financiamento demandam regras próprias e destinação dos valores, não pagamento livre presumido ao comprador. Arbitragem de consumo não se impõe só por cláusula de adesão; analisar consentimento e situação. Não inserir renúncia, acordo ou compromisso não autorizado. Custas, honorários, gratuidade e rito dependem do regime vigente. Concluir com fontes oficiais e limites da análise, sem garantia de resultado.

## Dicas

• A certidão de afetação importa para teto e prazo; não calcular automaticamente25% ou50%.
• Data e causa são essenciais: desistência/inadimplemento do comprador não se confunde com atraso da incorporadora ou arrependimento legal.
• Confira Temas1465/1466 e alcance de eventual suspensão; não chame afetação de tese julgada.
• Tema996 não é fundamento da vedação à perda total; use CDC53 e precedente efetivamente pertinente.
• Separe corretagem, pena, fruição, tributos e condomínio, com documentação e sem duplicidade.
• Atualização, mora e devolução devem seguir o regime específico; não usar fórmula automática INCC/Selic nem supor dano moral.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100021 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
