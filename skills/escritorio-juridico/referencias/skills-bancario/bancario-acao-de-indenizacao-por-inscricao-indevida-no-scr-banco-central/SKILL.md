---
name: "bancario-acao-de-indenizacao-por-inscricao-indevida-no-scr-banco-central"
description: "Organiza diagnóstico preliminar de possível inexatidão no SCR, distinguindo informação histórica legítima, atualização e erro, e avalia retificação e reparação apenas após cotejo regulatório e jurisprudencial essencial. Use quando: Quando relatório do SCR apresentar operação ou classificação contestada. Comparar data-base, data da consulta, pagamento, renegociação e instituição remetente antes de concluir erro. Sem normas atuais e fontes essenciais integrais, não gerar petição operacional, prazo de correção certificado ou indenização presumida."
---

# 9 — Ação de Indenização por Inscrição Indevida no SCR (Banco Central) (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Organiza diagnóstico preliminar de possível inexatidão no SCR, distinguindo informação histórica legítima, atualização e erro, e avalia retificação e reparação apenas após cotejo regulatório e jurisprudencial essencial.

## Quando usar

Quando relatório do SCR apresentar operação ou classificação contestada. Comparar data-base, data da consulta, pagamento, renegociação e instituição remetente antes de concluir erro. Sem normas atuais e fontes essenciais integrais, não gerar petição operacional, prazo de correção certificado ou indenização presumida.

## Prompt

```
Atue como assistente jurídico bancário e de proteção de dados. Este é um roteiro PRELIMINAR condicionado, não uma peça pronta. Não invente norma, prazo, informação financeira, dano ou precedente. Use [VERIFICAR: documento/fonte]. Não acesse conta, envie reclamação, compartilhe extrato ou dados financeiros, protocole ou negocie sem autorização específica. Revisão jurídica profissional obrigatória.

1. TRAVA REGULATÓRIA. Não apresentar a ResoluçãoCMN4571/2017 como norma atual universal: o índice oficial do BCB registra revogação pela CMN5037/2022 a partir de1/11/2022. Verifique texto integral aplicável à data, alterações e atos complementares/manuais antes de atribuir dever, prazo, limite de reporte, autorização de consulta, comunicação ou regime de dados. Índice, resumo e FAQ não são leitura integral da resolução. Se a fonte essencial estiver inacessível, manter diagnóstico e diligências; proibir peça protocolável, conclusão de infração regulatória e prazo concreto. Não atribuir prazo universal de10dias úteis à alegada 'Res.BCB4949/21' sem dispositivo válido e cotejo. A falta de acesso não suspende prazo real.

2. DEFINA O DADO. SCR não se confunde automaticamente com SPC/Serasa, score, cadastro positivo ou cadastro interno. Identifique instituição remetente, operação, valor, situação, mês/data-base e data de consulta, além de versões sucessivas do relatório. Não afirmar erro só porque operação paga aparece em período histórico; comparar situação verdadeira naquela data com atualização posterior. Informação verdadeira de passado não se torna inexata apenas pelo pagamento atual. Não pedir apagamento indiscriminado de todo histórico legítimo. Classificações, limiares e disponibilidade devem ser conferidos no regime atual, não fixados por memória.

3. ATUALIZAÇÃO, CORREÇÃO E PROVA. Separar ciclo regular de atualização após pagamento/renegociação de retificação de dado efetivamente errado. Os materiais informativos oficiais do BCB apontam que pagamento não atualiza o relatório instantaneamente e distinguem histórico e próxima data-base; confirme a orientação atual e seus limites antes de orientar prazo. Não converter prazo de processamento/reflexo no Registrato em prazo universal para reconhecer reclamação, nem aplicar automaticamente cinco dias úteis de cadastro restritivo comum. Solicite documentos de quitação, contrato, extrato do SCR por data-base, protocolo e resposta existentes; recusa de crédito exige prova e contexto próprio. Um print isolado não prova toda a cadeia causal. Boletim de ocorrência pode integrar prova de fraude, não substitui exame nem é condição universal de ação.

4. RESPONSÁVEL E FUNDAMENTO. Verificar responsabilidade da instituição remetente por dado e correção e deveres específicos de comunicação/consulta no regimeSCR, sem transpor mecanicamente Súmula359 para todo caso. Não incluir BCB como réu automaticamente por hospedar sistema, nem atribuir dever de corrigir à Serasa. Examinar legitimidade, conduta, relação de consumo, defeito, nexo e excludentes, quando aplicávelCDC14. CDC43 e LGPD exigem enquadramento próprio; não tratar consentimento como única base nem direito de correção como exclusão automática de informação verdadeira conservada legalmente. Não confundir SCR com a Lei12414 do cadastro positivo. Fontes de sigilo, LGPD, conservação, compartilhamento e poderes de representação essenciais devem ser lidas antes conclusão dependente.

5. DANO E TUTELA. Não afirmar dano moral in re ipsa por qualquer divergência, mera presença no sistema ou atraso aparente. Identificar natureza restritiva concreta da informação, irregularidade, divulgação/consulta e jurisprudência atual específica do SCR, inclusive tratamento de outros registros e eventual Súmula385; não afastá-la ou aplicá-la automaticamente. Dano material exige prejuízo e nexo demonstrados, não mera recusa de crédito convertida em valor indenizável. Pedido de tutela exige CPC300, probabilidade, perigo e reversibilidade, com escopo delimitado de correção/retificação, destinatário e datas-base pertinentes. Não prometer crédito aprovado, indenização ou retirada imediata por simples protocolo.

6. VIA E ENTREGA. Diferencie canais administrativos informativos (instituição/SAC/ouvidoria/reclamaçãoBC) da via judicial, sem impor exaurimento administrativo universal. Não enviar mensagens ou extratos por iniciativa do roteiro. Conferir competência/foro/rito/valor/prescrição e documentos de cada pedido; pedido de quitação não se confunde com inexistência originária. Entregar cronologia, tabela de divergências, hipótese jurídica e diligências com limites. Só avançar a minuta operacional após obter íntegra atual das normas e precedentes essenciais, resolver dados materiais e revisar profissionalmente. Se não houver suporte, declarar que não foi possível concluir irregularidade ou direito à indenização. Não declarar auditoria de sistema, cálculo, testeLLM ou validação de caso concreto não realizados.

DADOS: identidade mínima necessária; instituição e contrato; relatórios/data-base/data consulta; pagamento/renegociação; situação contestada; prova de divergência; protocolos existentes; decisão de crédito e prejuízo documentado; fontes/documentos faltantes. Nunca preencher lacunas por suposição.
```

## Dicas

1. Data-base histórica não é saldo atual: pagamento não apaga necessariamente histórico legítimo.
2. Não usar4571 como norma vigente sem recorte temporal; conferir5037 e alterações integrais.
3. Prazo de atualização, processamento da correção e resposta à reclamação são distintos; não inventar10dias úteis.
4. SCR não é automaticamente Serasa/score/cadastro positivo; legitimidade e dano exigem exame específico.
5. Fonte essencial inacessível mantém diagnóstico preliminar, não peça pronta nem prazo suspenso.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 9 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
