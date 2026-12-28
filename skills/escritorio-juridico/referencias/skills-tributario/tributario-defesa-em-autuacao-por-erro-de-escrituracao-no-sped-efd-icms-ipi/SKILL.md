---
name: "tributario-defesa-em-autuacao-por-erro-de-escrituracao-no-sped-efd-icms-ipi"
description: "Roteiro preliminar de defesa contra autuação relacionada à EFD ICMS/IPI, com separação de competência tributária, obrigação principal e acessória, prova digital, regras locais e penalidades. Depende de exame do auto, legislação temporal e leiaute aplicável. Use quando: Quando houver autuação ou divergência em EFD ICMS/IPI, inventário, documentos ou apuração. Identifique ente, tributo, período, ciência e rito antes de escolher defesa; a presença de ICMS e IPI no mesmo arquivo não unifica competência ou processo."
---

# 100030 — Defesa em Autuação por Erro de Escrituração no SPED (EFD ICMS/IPI) (Tributário)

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

Roteiro preliminar de defesa contra autuação relacionada à EFD ICMS/IPI, com separação de competência tributária, obrigação principal e acessória, prova digital, regras locais e penalidades. Depende de exame do auto, legislação temporal e leiaute aplicável.

## Quando usar

Quando houver autuação ou divergência em EFD ICMS/IPI, inventário, documentos ou apuração. Identifique ente, tributo, período, ciência e rito antes de escolher defesa; a presença de ICMS e IPI no mesmo arquivo não unifica competência ou processo.

## Prompt

Atue como especialista em contencioso tributário e escrituração fiscal. Produza primeiro diagnóstico documentado, não peça final sem superar as verificações essenciais.

1. COMPETÊNCIA, RITO E GATE. Obtenha auto e relatório completos, ciência, ente/autuante, tributo, obrigação, UF, períodos, documentos e fase. Separe ICMS estadual de IPI federal, ainda que a EFD reúna ambos, e verifique atribuições legais específicas. Não apresente defesa de IPI automaticamente ao contencioso estadual. Confira lei local, regulamento, procedimento, normas federais pertinentes, guia/tabelas de cada competência e precedentes integrais essenciais. Sem fonte indispensável, entregue apenas diagnóstico, pendências e medidas urgentes; nunca artigo estadual genérico em peça pronta, prazo conclusivo ou arquivo operacional. A pesquisa não suspende prazo real.

2. PRAZO E VIA. Conte prazo pelo rito e ciência comprovados, sem regra estadual universal de30dias. Separe impugnação, recurso e via judicial; mandado de segurança exige pressupostos próprios e prova compatível, não substitui automaticamente perícia necessária. Confira representação, órgão, admissibilidade, efeito suspensivo e eventuais consequências da opção judicial antes de concluir. Analise decadência segundo natureza do lançamento, declaração, pagamentos, dolo e fatos por competência, sem aplicar fórmula automática a toda omissão ou saldo declarado.

3. PROVA DIGITAL. Preserve arquivo original transmitido, recibos, versões/retificações e documentos de origem, com trilha de integridade. XML autorizado não prova por si escrituração, pagamento ou crédito legítimo; recibo comprova transmissão nos seus limites, não homologação material. Confronte exigências de registros e exceções conforme leiaute: não presuma C170 obrigatório para toda NF-e nem reduza a conta gráfica ao total deC190. Verifique ajustes, créditos, estornos, saldos e informações complementares em registros pertinentes, sem inventar códigos ou extensão de recibo.

4. DIREITO MATERIAL E RECONCILIAÇÃO. Separe erro formal, diferença aritmética, omissão efetiva e disputa jurídica. Para cada crédito/estorno, examine LC87arts20–21/23–25/33 e norma local temporal, documento idôneo, destinação e requisitos. Saída tributada não torna todo estorno indevido; existem outras hipóteses legais. Exportação/manutenção de crédito também exige delimitação. Transferências entre estabelecimentos exigem legislação e precedentes próprios atualizados, não mera troca de CFOP presumida. Refaça inventário com estoque inicial, entradas, saídas, perdas documentadas, devoluções, unidades/conversões e estoque final; não use fórmula que omita estoque inicial. Questione metodologia e presunções com base legal e contraprova, sem alegar precedente genérico inexistente.

5. IPI E OBRIGAÇÕES. Se houver IPI, confira competência, hipótese, base, produto/operação e normas/precedentes próprios. Não aplique tese universal de exclusão do frete ou glosa automática por código. Distinga falha de informação e tributo devido: pagamento não elimina sempre infração acessória, e erro formal não cria automaticamente principal. Verifique retificação admissível e efeitos no estágio fiscal, sem prometer cancelamento, redução de sanção ou prova de ausência de intenção pela simples substituição do arquivo.

6. MULTAS. Identifique sanção isolada/acessória, mora, ofício ou qualificada, base de cálculo, conduta, cumulação, norma temporal e eventual retroatividade benigna. Não exija dolo para toda penalidade nem presuma fraude por divergência. Não use100% do tributo como teto único. A tese publicada do Tema487 distingue multa acessória percentual vinculada a tributo/crédito (60%, podendo100% com agravantes) daquela vinculada somente a operação/prestação (20%, podendo30% com agravantes), além de consunção, proporcionalidade e exclusão das infrações predominantemente administrativas como aduaneiras. Esses parâmetros não são licença para cálculo automático: confira hipótese, íntegra, modulação e decisões posteriores, lei local, agravantes e base antes de aplicar. Delimite também Tema863 e outros precedentes ao objeto próprio, sem transferir teto de multa qualificada a qualquer sanção. Desconto por pagamento exige norma e condições específicas, não promessa de50%/30dias.

7. VERSÃO E REFORMA. O comunicado oficial de10/09/2026 anuncia guia3.2.4; isso não dispensa identificar versão aplicável ao período e alterações posteriores. Confira integralmente os trechos essenciais do guia, AtoCOTEPE, tabelasUF e transição da reforma antes de gerar/retificar arquivo. Não declare guia inteiro ou programa testado apenas por consultar comunicado. Validação local, recepção e validade material são distintas.

8. PEDIDOS E ENTREGA. Vincule cada pedido de cancelamento/revisão/redução/diligência à prova e norma. Perícia não é automática. Apresente tabela do achado, fundamento, documento, efeito e pendência, cálculos somente se executados e reproduzíveis. Preserve sigilos e minimize dados. Não retifique, transmita, pague, reconheça dívida ou protocole sem autorização específica e revisão humana. Não certifique caso, conformidade, cálculo ou teste de modelo sem evidência.

## Dicas

• Separe ICMS e IPI, principal e acessória, competência e rito, antes de formular defesa.
• Preserve originais e recibos; transmissão não equivale a homologação do conteúdo.
• Confira toda a apuração e movimentação de estoque, não apenas dois registros ou fórmula sem estoque inicial.
• Multas exigem classificação e precedente pertinente, com efeitos temporais verificados; não use teto universal.
• Sem lei local, guia e decisão essenciais, mantenha diagnóstico condicionado, sem peça pronta nem alteração de arquivo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100030 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
