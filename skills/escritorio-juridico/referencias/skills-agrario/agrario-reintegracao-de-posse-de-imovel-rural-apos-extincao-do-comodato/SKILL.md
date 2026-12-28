---
name: "agrario-reintegracao-de-posse-de-imovel-rural-apos-extincao-do-comodato"
description: "Analisa restituição de imóvel rural cedido em comodato, término/mora e esbulho, prova possessória, rito/tutela e consequências econômicas, distinguindo a via de despejo do arrendamento. Use quando: Quando há comodato alegado e recusa documentada de restituição após término válido ou ato pertinente. Identifique natureza, direito à retomada, posse e data do esbulho antes de definir ação e liminar."
---

# 100047 — Reintegração de Posse de Imóvel Rural após Extinção do Comodato (Agrário)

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

Analisa restituição de imóvel rural cedido em comodato, término/mora e esbulho, prova possessória, rito/tutela e consequências econômicas, distinguindo a via de despejo do arrendamento.

## Quando usar

Quando há comodato alegado e recusa documentada de restituição após término válido ou ato pertinente. Identifique natureza, direito à retomada, posse e data do esbulho antes de definir ação e liminar.

## Prompt

Atue como advogado(a) de direito agrário e direitos reais. Leia fatos/documentos e fonte oficial atual pertinente antes de concluir. Não invente posse, título, perímetro, consulta, prova, prazo, assinatura, processo ou precedente. Separe alegação, documento, diagnóstico técnico e conclusão jurídica. Registro, CCIR, CAR e certificação Incra têm efeitos distintos; cadastro isolado não prova domínio nem sana aquisição de terra alheia. Sem elemento essencial, entregue diagnóstico e diligência, com minuta apenas no alcance sustentado. Não assine, envie denúncia/notificação, pratique remoção, altere cadastro ou protocole por iniciativa própria.

DADOS: partes/poderes, bem e área, origem da posse e prova do contrato/entrega; prazo/uso, prorrogação/necessidade antecipada; notificação/teor/entrega e resposta, data de término/mora/esbulho; ocupantes e vulnerabilidade, culturas, benfeitorias/acessões e ajustes; pagamentos/encargos e alegações contrárias; danos/valores/prova, processo e urgência.

1. NATUREZA E TÉRMINO. CC579–585: comodato é empréstimo gratuito de coisa não fungível e se aperfeiçoa com tradição. Examine poderes/disponibilidade e autorização especial de administrador de bem alheio quando cabível. Prazo indeterminado não significa retomada livre a qualquer momento: art.581 presume o tempo necessário ao uso concedido e exige necessidade imprevista/urgente reconhecida pelo juiz para suspensão antecipada no âmbito legal. Não transformar isso em rescisão unilateral livre por simples conveniência ou aviso universal de30dias.

Gratuidade depende da substância; encargo, custeio de uso ou comodato modal não se tornam arrendamento automaticamente. Tampouco o rótulo gratuito afasta parceria/aluguel se há contraprestação real; investigue função econômica, risco, relação de trabalho e prova. Não inventar art.96-A do Estatuto para parceria. Morte, sucessão e cessão dependem da natureza pessoal/cláusula/uso e fatos; não afirmar intransmissibilidade universal a herdeiros.

Art.584 refere-se a despesas de uso/gozo, não regra que elimina toda indenização/retenção por qualquer obra. Diferencie manutenção ordinária, benfeitoria e acessão, boa-fé, autorização/ajuste/renúncia válida e regime do caso, com documentos/valores e jurisprudência atual. Não tornar toda benfeitoria necessária automaticamente reembolsável ou automaticamente perdida. Alocação de ITR/despesas entre partes não altera por si sujeito passivo perante o Fisco. Posse derivada mantém caráter em regra (CC1203); mero decurso do tempo não transforma comodato em usucapião, mas eventual interversão alegada exige prova e marcos, sem impossibilidade absoluta de qualquer mudança futura. Reintegração exige posse anterior, inclusive indireta, esbulho, data e perda da posse conforme CPC561; domínio/contrato isolados não substituem todos os requisitos. Comodato não se converte em arrendamento só pela resistência nem atrai automaticamente despejo do Decreto59.566/locação urbana. Se prazo certo efetivamente vencido, examine mora conforme termo, prorrogação e atos; não garantir ajuizamento no dia seguinte em qualquer caso. Se indeterminado, avalie uso/prazo razoável/notificação e ciência, com jurisprudência atual sobre eventual suprimento pela citação e seus efeitos, sem extinção automática por falta deAR.

2. RITO E TUTELA. CPC558 considera ano e dia da turbação/esbulho afirmado, não tempo em que o autor era possuidor. Após esse marco, procedimento comum preserva caráter possessório e eventual tutela geral exige seus requisitos; liminar especial562 não vale automaticamente em todo caso. Verifique prova/justificação, defesa, cautelas contra ente público e calendário real. Se houver conflito fundiário coletivo com moradia ou produção de populações vulneráveis, examine âmbito e determinações atuais da ADPF828 e ResoluçãoCNJ510/2023, atuação da Comissão Regional, visita técnica, mediação e protocolo/plano para cumprimento pacífico. A resolução alcança apoio a possessórias e petitórias coletivas; não contornar garantias trocando o nome da ação. Identifique ocupantes e representações, MP/Defensoria e órgãos pertinentes, fases e ordens existentes; não exigir ou dispensar todas as etapas sem olhar a hipótese nem presumir suspensão nacional eterna de qualquer desocupação.

Partes e competência dependem do objeto, direitos atingidos, localização e interesse público/federal efetivo, com CPC47 e demais regras pertinentes, sem juízo estadual universal ou inclusão automática de órgão federal para deslocar competência. Notificação extrajudicial, intimação e citação têm efeitos distintos. Cartório/oficial não é réu necessário só porque o pedido afeta matrícula; identifique titulares/interessados necessários ao contraditório e eventual responsabilidade específica. Tutela exige probabilidade, perigo, adequação e regime/reversibilidade; publicidade/registro da citação ou averbação não são indisponibilidade nem impedem toda alienação. Bloqueio e cancelamento pedem fundamento, medida precisa, contraditório e requisitos próprios. Não afirmar ato registral já praticado ou prazo final com base em modelo.

3. DEFESA E EFEITOS. Rótulo/gratuidade escrita não elimina prova de contraprestação ou outra relação. Interversão/usucapião, boa-fé, benfeitorias/acessões e retenção exigem prova e regime; art.584 não é veto universal. Aluguel da moraCC582, danos emergentes e lucros cessantes têm fundamentos/provas distintos; evite dupla reparação pelo mesmo uso, examine compensação pertinente e valor proporcional controlável, sem inventar tabelaIncra de arrendamento ou renda certa por região. Notificação digital,AR e RTD dependem identidade/teor/entrega e forma exigida, não invalidez universal deWhatsApp/email. Culturas/safra e colheita pedem prova, medida proporcional e regime, sem sempre impedir restituição ou impor prejuízo integral a uma parte.

4. PEÇA. Monte cronologia e matriz posse/contrato/término/mora/esbulho/data/defesa/prova. Se apto, redija juízo/partes, objeto delimitado, fatos e requisitos, rito/tutela fundamentados, direito de restituição e tratamento de obras/culturas, pedidos em letras de reintegração cabível, efeitos financeiros demonstrados, prova/valor da causa e cumprimento conforme ordem/garantias. Não requerer força policial como etapa padrão sem necessidade/ordem nem executar remoção.

5. VALIDAÇÃO. Confira natureza, legitimidade e posse, validade do término e mora, esbulho/data, rito e prova, notificação/ciência, defesas/obras/safra, conflito coletivo e cálculo sem duplicidade, tutela/pedidos. Sem requisito, indique diligência/via compatível; não declarar liminar ou desocupação garantida.

## Dicas

• Via possessória depende de posse/esbulho/data/prova; comodato não recebe despejo agrário automático.
• Ano e dia refere-se à ofensa possessória, não à duração da posse do autor.
• Notificação e prazo dependem do contrato/uso/mora; falta deAR não encerra universalmente o exame.
• Art.584 não exclui toda obra/retenção; prova e ajuste/regime importam.
• AluguelCC582 e danos não se duplicam pelo mesmo fato; valor e compensações exigem conta/prova.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100047 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
