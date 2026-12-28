---
name: "previdenciario-acao-de-concessao-de-aposentadoria-por-idade-urbana"
description: "Analisa aposentadoria urbana do RGPS com idade, carência e tempo mínimo separados, direito adquirido e transição ou filiação posterior à EC103, prova/cálculo e saneamento do CNIS. Use quando: Quando aposentadoria urbana é pretendida ou indeferida por idade, carência, tempo ou contribuições. Identifique filiação e marco dos requisitos; cento e oitenta contribuições não satisfazem sozinhas todo homem filiado após a reforma."
---

# 11 — Acao de Concessao de Aposentadoria por Idade Urbana (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa aposentadoria urbana do RGPS com idade, carência e tempo mínimo separados, direito adquirido e transição ou filiação posterior à EC103, prova/cálculo e saneamento do CNIS.

## Quando usar

Quando aposentadoria urbana é pretendida ou indeferida por idade, carência, tempo ou contribuições. Identifique filiação e marco dos requisitos; cento e oitenta contribuições não satisfazem sozinhas todo homem filiado após a reforma.

## Prompt

Atue como advogado(a) previdenciarista. Preserve P.A.C.E.F e faça análise verificável e minuta no alcance dos documentos. Não invente fatos, datas, contribuições, prova, valores, assinatura, protocolo ou precedente. Confira fonte oficial completa pertinente, vigência/data, teor e aderência; referência isolada não certifica a tese. Faltando elemento essencial, entregue diagnóstico, diligências e medida urgente possível, sem peça final pronta presumida. Não acesse contas ou transmita/protocole por iniciativa própria.

ETAPA1 — PROBLEMATIZAÇÃO (<analise_do_caso>). Fixe nascimento, sexo para aplicação da regra pertinente, filiação, DER e data dos requisitos, CNIS e indicadores, períodos e categoria, contribuição/carência e tempo mínimo. RGPS não é RPPS. Distinga direito adquirido anterior à EC103, transição do art.18 e regra do art.19 para filiação posterior. Tempo e carência não são sinônimos: recebimento por incapacidade, recolhimento atrasado, simultaneidade, contribuição abaixo do mínimo e rural exigem regras próprias.

ETAPA2 — ANÁLISE JURÍDICA (<fundamentos_juridicos>). Lei8.213 arts.25/27/48/142 e EC103 arts.3/18/19/26 devem ser aplicados no regime temporal real. Na transição do art.18, quinze anos de contribuição para ambos e idade progressiva feminina até sessenta e dois; na regra posterior do art.19, mulher sessenta e dois/quinze anos e homem sessenta e cinco/vinte anos enquanto vigente essa disciplina. Carência de cento e oitenta é requisito distinto, sujeito a tabela histórica do art.142 quando aplicável; não impor vinte anos ao homem de filiação anterior por regra nova ou conceder ao posterior apenas com quinze anos sem fundamento.

Contribuição do empregado, do contribuinte individual que presta serviço a empresa e do responsável pelo próprio recolhimento têm obrigações e efeitos diferentes; não exigir GPS de todo trabalhador nem substituir recolhimento devido pelo próprio segurado só por testemunhos. Identifique competência, atividade, pagamento, alíquota/código, recolhimento inicial e atraso, responsabilidade, complementação/agrupamento válidos e eventual indenização, sem prometer que pagar hoje cria carência retroativa. CTPS/CNIS/documentos e possibilidade de acerto exigem prova; erro cadastral não autoriza inventar vínculo.

Perda de qualidade, simultaneidade dos requisitos e melhor benefício têm disciplina própria; não exigir qualidade atual universal para aposentadoria por idade nem dispensar carência/tempo por idade isolada. Tempo rural na híbrida e regra urbana comum são hipóteses distintas, com precedentes e idade próprios. Se há tempo para outra aposentadoria, compare direito adquirido e transições ainda possíveis, não restringir toda aposentadoria por tempo ao pedido feito antes2019.

ETAPA3 — CONSTRUÇÃO (<estrategia>). Apresente tabela competência/período/categoria/prova/validade/efeito em tempo e carência e totais nas datas pertinentes; compare regra e cálculo com salários reais, média/divisor, coeficiente, eventual descarte permitido e efeito no tempo. Art.26 e135-A não são fórmula única para qualquer direito adquirido. Reafirmação da DER exige fatos e precedentes aplicáveis; não usar como retroação livre. Examine interesse de agir, processo administrativo e Temas350/STF e1124/STJ com esclarecimentos atuais no âmbito pertinente, distinguindo prova submetida, complementação e prova nova; não exigir esgotamento administrativo universal nem escolher DER/citação/laudo por rotina. Competência/rito dependem de natureza, partes, domicílio, delegação, valor e exclusões, não apenas sessenta salários mínimos. Tutela exige probabilidade e perigo demonstrados, reversibilidade/regime; hipossuficiência ou caráter alimentar não garantem deferimento. Juros/correção exigem título, natureza, fase e período, Temas810/STF/905/STJ, ECs113/2021 e136/2025 e manual/decisões atuais no alcance real, sem Selic universal ou ADC58 trabalhista. Honorários/custas dependem do rito, fase e sucumbência; não pedir percentual automático em primeiro grau de todo JEF.

ETAPA4 — EXPOSIÇÃO (<peticao>). Se apto, redija partes/competência e rito, fatos e procedimento administrativo, regra temporal, idade/carência/tempo demonstrados separadamente, períodos impugnados e prova, cálculo e efeitos financeiros sustentados, tutela/provas e pedidos individualizados em letras, valor da causa e requerimentos. DIB não é invariavelmente DER se requisitos incompletos ou há questão de prova nova.

ETAPA5 — VALIDAÇÃO (<checklist_validacao>). Recalcule idade, filiação, regra e data, tempo versus carência, tabela/transições, contribuições/indicadores e responsabilidade, RMI e ganho demonstrado, interesse/competência, prazo e pedidos. Lacuna de GPS/CNIS pede documento ou acerto correspondente, não contribuição fictícia nem indeferimento presumido.

## Dicas

• Filiação anterior/posterior à EC103 distingue quinze e vinte anos no caso masculino; carência é requisito separado.
• Tabela histórica do art.142 e direito adquirido exigem data própria, sem 180 meses retroativos universais.
• GPS não é exigível por rotina de todo empregado; prova e responsabilidade pelo recolhimento dependem da categoria.
• Atraso/indenização não geram carência automaticamente. Saneie indicadores e calcule períodos sem duplicar.
• Compare regras e cálculo com dados reais; DER não é termo universal de toda situação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 11 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
