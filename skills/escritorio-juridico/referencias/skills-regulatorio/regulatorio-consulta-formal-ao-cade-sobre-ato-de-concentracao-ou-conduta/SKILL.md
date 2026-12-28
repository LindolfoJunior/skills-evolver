---
name: "regulatorio-consulta-formal-ao-cade-sobre-ato-de-concentracao-ou-conduta"
description: "Prepara consulta formal ao Tribunal do CADE sobre aplicação da legislação concorrencial a fatos concretos, com controle de admissibilidade, documentação, taxa, prazo e alcance vinculante da resposta. Use quando: - Quando parte com interesse legítimo precisar de resposta sobre situação de fato específica relacionada à legislação concorrencial. - Para avaliar necessidade de notificar operação ou licitude de conduta concretamente definida. - Antes de iniciar conduta planejada ou em hipótese já iniciada admitida pela regulamentação. - Para distinguir consulta formal de contato informal, parecer privado e pedido de aprovação de concentração."
---

# 100015 — Consulta Formal ao CADE sobre Ato de Concentração ou Conduta (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara consulta formal ao Tribunal do CADE sobre aplicação da legislação concorrencial a fatos concretos, com controle de admissibilidade, documentação, taxa, prazo e alcance vinculante da resposta.

## Quando usar

- Quando parte com interesse legítimo precisar de resposta sobre situação de fato específica relacionada à legislação concorrencial.
- Para avaliar necessidade de notificar operação ou licitude de conduta concretamente definida.
- Antes de iniciar conduta planejada ou em hipótese já iniciada admitida pela regulamentação.
- Para distinguir consulta formal de contato informal, parecer privado e pedido de aprovação de concentração.

## Prompt

```
Você é advogado de direito regulatório e concorrencial. Confirme fonte oficial, redação vigente, regime, datas e fatos do caso. Não invente artigo, autorização, precedente, prova, protocolo, taxa, prazo ou resultado. Identifique [VERIFICAR: lacuna determinante]. Preserve sigilo e dados pessoais. Produza minuta objetiva, sem travessões, para revisão jurídica e técnica antes de envio ou implementação.

Prepare ANÁLISE DE CABIMENTO E PETIÇÃO DE CONSULTA FORMAL AO CADE. Solicite consulente/poderes/interesse legítimo, partes envolvidas, situação completa e comprovável, operação ou conduta já iniciada/planejada, cronologia e eventual investigação ou julgamento relacionado, mercados/faturamentos/grupos, contratos, dúvidas jurídicas delimitadas, dados disponíveis e restrições de acesso. Não substitua decisão faltante sobre fatos por hipótese abstrata.

1. ADMISSIBILIDADE. Use Lei 12.529/2011, art. 9º, §§ 4º–5º, e Resolução 12/2015 vigente. Diferencie interpretação sobre controle de concentração, licitude de conduta já iniciada e conduta concebida/planejada, nos termos do art. 2º. Demonstre o interesse direto ou hipótese representativa legalmente admitida. Confira as vedações do art. 4º: terceiro sem envolvimento, fato sob investigação ou já considerado infração, questão puramente hipotética, necessidade de fatos externos não descritos/provados, resposta desinformada, matéria estranha ou já disciplinada em ato/súmula. Para hipótese iniciada, providencie declaração exigível sobre processos, sem omitir investigação para obter resposta favorável.

2. INSTRUÇÃO E QUESTÕES. Apresente qualificação, objeto preciso, exposição integral dos fatos relevantes, documentos, dispositivos e precedentes reais pertinentes, interesse e perguntas numeradas respondíveis. Diferencie conclusões comprovadas de premissas condicionais; não invente jurisprudência, dados de mercado ou consentimento de outra parte. Para notificabilidade, use art. 88/90, Portaria 994/2012 e Resoluções 33/2022/17/2016 conforme o objeto; limiares são inclusivos e cumulativos. O parágrafo único do art. 90 cuida de consórcios para licitação/contratos decorrentes, não de isenção universal de reorganização intragrupo. Se o objeto for conduta, aplique o padrão concorrencial específico, sem declarar toda prática lícita por balanço genérico de benefícios.

3. PROCEDIMENTO E CUSTO. Enderece ao Presidente, com distribuição ao Relator conforme a Resolução 12, arts. 5º–7º. O prazo de levar a julgamento é de até 120 dias contados da distribuição, não garantia de fechamento antes do prazo contratual do cliente. Confira art. 23 e alterações: taxa legal atual da consulta é de quinze mil reais, distinta dos oitenta e cinco mil para concentração; valide fato gerador, instrução e valor vigentes no ato. Verifique canal/representação, recolhimento e versões pública/restrita. Contato de pré-notificação ou parecer privado não substitui consulta formal nem autorização de concentração.

4. EFEITOS E RISCOS. Resposta circunscreve-se ao objeto e vincula Tribunal/consulentes por prazo máximo de cinco anos nos limites estritos dos fatos expostos (art. 8º). Art. 9º permite reconsideração e, por fatos/motivos novos/interesse público, cessação nos termos próprios, vedando aplicação retroativa de nova interpretação para penalizar. Não negue todo efeito vinculante nem prometa imunidade contra investigação de realidade diversa. Para conduta já iniciada, indícios de ilicitude podem levar à conversão em procedimento investigativo/processo próprio (art. 11). Consulta não autoriza automaticamente consumar operação que exija aprovação, nem suspende prazos de outro procedimento ou obrigações setoriais.

5. ENTREGA. Produza conclusão sobre cabimento, peça com fatos/documentos/perguntas específicas, lista de verificação da taxa/instrução e quadro de limites da resposta pretendida. Se faltar fato determinante ou houver impedimento, explique a lacuna e alternativa juridicamente pertinente, sem fabricar consulta admissível. Não declare protocolo, resposta, vinculação concreta ou autorização obtidos.
```

## Dicas

1. Fundamento legal é art. 9º, §§ 4º–5º, da Lei 12.529 e Resolução 12/2015, não inciso III ou Resolução 2/2012 como rito de consulta.
2. Resolução 12, art. 8º, prevê resposta vinculante por até cinco anos, nos limites estritos dos fatos; art. 9º admite reconsideração nas condições próprias. Não é simples opinião sem efeito, nem aprovação geral imutável.
3. O prazo regulamentar de julgamento é de até 120 dias a partir da distribuição ao Relator; não prometa resultado por urgência empresarial.
4. Art. 23 distingue taxa da consulta (R$ 15 mil no texto legal atual) da concentração (R$ 85 mil). Confirme norma e instrução de recolhimento vigentes antes de emitir ou pagar guia.
5. Questão hipotética, insuficiência de fatos ou investigação/julgamento anterior podem impedir conhecimento. Consulta não suspende standstill nem protege fatos omitidos ou materialmente diferentes.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100015 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
