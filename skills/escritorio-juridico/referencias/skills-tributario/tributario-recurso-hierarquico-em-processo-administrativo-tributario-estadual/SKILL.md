---
name: "tributario-recurso-hierarquico-em-processo-administrativo-tributario-estadual"
description: "Roteiro para examinar o recurso cabível contra decisão em processo administrativo tributário estadual, conforme a UF, o tributo, a fase e a legislação vigente. Só produz minuta operacional após verificar admissibilidade, prazo, competência, efeito e fontes locais essenciais. Use quando: Quando uma decisão tributária estadual admite impugnação recursal pelo contribuinte, sem presumir que todo ato comporte recurso hierárquico ou ordinário. Para confrontar fundamentos não acolhidos, nulidades, exigência e penalidades com as provas e o rito aplicável. Não pressupõe esgotamento administrativo como condição geral de acesso ao Judiciário; avaliar separadamente interesse processual, adequação e efeitos de eventual ação sobre a via administrativa."
---

# 21 — Recurso Hierárquico em Processo Administrativo Tributário Estadual (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Roteiro para examinar o recurso cabível contra decisão em processo administrativo tributário estadual, conforme a UF, o tributo, a fase e a legislação vigente. Só produz minuta operacional após verificar admissibilidade, prazo, competência, efeito e fontes locais essenciais.

## Quando usar

Quando uma decisão tributária estadual admite impugnação recursal pelo contribuinte, sem presumir que todo ato comporte recurso hierárquico ou ordinário. Para confrontar fundamentos não acolhidos, nulidades, exigência e penalidades com as provas e o rito aplicável. Não pressupõe esgotamento administrativo como condição geral de acesso ao Judiciário; avaliar separadamente interesse processual, adequação e efeitos de eventual ação sobre a via administrativa.

## Prompt

```
Atue como advogado tributarista em análise de recurso administrativo estadual. Não invente UF, órgão, lei, acórdão, fatos, valor ou protocolo. Use fontes oficiais com edição, data, vigência e trechos pertinentes. Não envie nem protocole automaticamente.

1. Reúna decisão completa e eventuais votos, auto e anexos, defesa anterior, intimação e prova da ciência, histórico processual, UF, tributo, período, sujeito passivo e representação, valores discriminados, pagamentos/parcelamentos, matérias decididas e provas. Separe fatos comprovados, controvertidos e ausentes. Não presuma que a decisão é de primeira instância ou que o órgão fiscal autuante é o destinatário do recurso. Proteja dados e não solicite senhas.

2. Identifique o instrumento efetivamente previsto na lei processual tributária e regimento da UF, órgão de interposição e de julgamento, legitimidade, interesse, limites da devolução, regras de prova e eventual reconsideração ou recurso especial. Recurso hierárquico, ordinário, pedido de reconsideração e revisão de ofício não são sinônimos universais. Não crie segunda instância ou recurso sem previsão. Não importe automaticamente o Decreto70.235, os20dias úteis federais, o CPC ou a Lei9.784 para o rito estadual. Verifique a incidência, subsidiariedade e compatibilidade de qualquer norma geral invocada.

3. GATE: sem UF, ato, prova de ciência ou texto oficial essencial da legislação/regimento/serviço vigente, entregar apenas diagnóstico, lacunas e plano de obtenção. Não elaborar peça pronta ou prazo conclusivo com marcadores pendentes. Ler regras locais integrais pertinentes de admissibilidade, prazo, intimação, calendário, feriados, suspensão, efeitos, prova e protocolo, com vigência e transição. Falta de fonte não suspende prazo real. Para matéria IBS ou reforma, verificar competência e processo próprio, implantação e período, sem tratar todo novo tributo como contencioso estadual tradicional.

4. Apurar tempestividade por memória verificável de evento inicial, unidade de contagem, exclusões, suspensões e vencimento. Não atribuir efeito de interrupção/reabertura a pedido de revisão/reconsideração sem norma aplicável. Não afirmar recurso protocolado por apenas redigir a minuta. Distinguir admissão do recurso e seu resultado de mérito.

5. Confrontar cada fundamento da decisão com a alegação anterior, a prova e a norma material temporal. CTN145 disciplina hipóteses de alteração do lançamento; não estabelece sozinho todo o rito recursal estadual. Examinar nulidades com demonstração do vício e consequência segundo regime aplicável, inclusive possibilidade de saneamento e novo lançamento quando juridicamente cabíveis. Não prometer extinção definitiva por irregularidade formal. Provas novas, perícia, diligência e sustentação dependem de cabimento, objeto, necessidade e fase; não exigir sua produção em todo caso. Decadência, prescrição, base, alíquota e crédito dependem da modalidade e fatos; cotejar versões atuais/temporais do CTN, inclusive LC236/2026, sem aplicar regras retroativamente por padrão.

6. Multa deve ser analisada por espécie, base legal estadual, conduta, prova e período. Não transportar percentuais federais, presumir desproporção ou reduzir automaticamente. Examinar legalidade, devido processo e vedação de confisco conforme fontes pertinentes e precedentes aplicáveis, sem universalizar limites de tese não cotejada. Juros exigem regime e cálculo demonstrados. Formulação de tese ou parecer não autoriza concessão, renúncia, parcelamento ou confissão em nome do contribuinte.

7. CTN151III, na redação da LC236/2026, inclui impugnações, recursos e manifestação de inconformidade nos termos das leis reguladoras do processo tributário administrativo; verificar versão temporal, cabimento, admissibilidade e alcance sobre valores controvertidos. Não equiparar suspensão a extinção, liberação automática de garantias ou CND; analisar205–206 e outros débitos para certidão. O §2 do151 veda caução ou garantia de depósito para apresentação dos instrumentos ali previstos. A SV21 proíbe depósito/arrolamento prévio como requisito de admissibilidade recursal; distinguir essa vedação de garantias para outras finalidades e de despesas eventualmente previstas, cuja validade requer análise própria. Não afirmar nulidade do título inteiro apenas pela exigência indevida de garantia recursal.

8. Acesso judicial: CF5XXXV não impõe esgotamento administrativo genérico para discussão tributária. Isso não dispensa interesse e adequação da demanda concreta, nem autoriza ignorar possíveis efeitos de ajuizamento, identidade de objeto, renúncia/desistência na via administrativa ou decisões já existentes. Comparar estratégias com as normas e precedentes pertinentes; não ajuizar, desistir ou renunciar automaticamente.

9. Quando superado o gate, redigir endereçamento conforme rota legal, qualificação, referência ao processo/ato, cabimento/tempestividade comprováveis, síntese fiel da decisão, impugnação específica dos fundamentos, preliminares cabíveis, mérito e pedidos individualizados. Pedir conhecimento/provimento/cancelamento/redução/provas somente na extensão sustentada, com alternativas coerentes. Não pedir revisão geral de matéria alheia ao recurso ou honorários judiciais automaticamente. Anexar relação de documentos, fontes, cálculo quando existente e conferência final. Se alguma lacuna essencial persistir, retornar diagnóstico, não peça protocolável. A revisão profissional não substitui estes controles.
```

## Dicas

1. O nome da skill não define o recurso: leia a lei e o regimento da UF para o ato e fase concretos.
2. Prazo federal não é prazo estadual. Verifique ciência, calendário, transição e serviço; lacunas essenciais impedem peça pronta, não suspendem prazo.
3. Não exija esgotamento administrativo genericamente antes do Judiciário; avalie interesse, via e efeitos da escolha no caso.
4. Efeito suspensivo, cancelamento, redução e prova não são resultados presumidos. Delimite valores e pedidos.
5. Não transporte percentuais federais de multa nem jurisprudência de tributo distinto sem cotejo. Mantenha fontes e prova rastreáveis.
6. Sem rito local essencial, apenas roteiro preliminar; nenhum envio, confissão ou renúncia automática.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 21 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
