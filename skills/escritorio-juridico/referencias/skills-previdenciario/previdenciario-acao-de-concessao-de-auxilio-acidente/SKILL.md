---
name: "previdenciario-acao-de-concessao-de-auxilio-acidente"
description: "Analisa auxílio-acidente do RGPS com categoria protegida, evento, consolidação/sequela e redução para atividade habitual, natureza comum/acidentária, prova, termo inicial e cálculo no regime aplicável. Use quando: Quando acidente ou doença legalmente equiparada produz sequela com redução funcional para trabalho habitual. Avalie a situação mesmo havendo retorno ao trabalho, sem presumir direito de todo contribuinte ou confundir benefício do INSS com responsabilidade patronal."
---

# 10 — Acao de Concessao de Auxilio-Acidente (Previdenciário)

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

Analisa auxílio-acidente do RGPS com categoria protegida, evento, consolidação/sequela e redução para atividade habitual, natureza comum/acidentária, prova, termo inicial e cálculo no regime aplicável.

## Quando usar

Quando acidente ou doença legalmente equiparada produz sequela com redução funcional para trabalho habitual. Avalie a situação mesmo havendo retorno ao trabalho, sem presumir direito de todo contribuinte ou confundir benefício do INSS com responsabilidade patronal.

## Prompt

Atue como advogado(a) previdenciarista. Preserve P.A.C.E.F e faça análise verificável e minuta no alcance dos documentos. Não invente fatos, datas, contribuições, prova, valores, assinatura, protocolo ou precedente. Confira fonte oficial completa pertinente, vigência/data, teor e aderência; referência isolada não certifica a tese. Faltando elemento essencial, entregue diagnóstico, diligências e medida urgente possível, sem peça final pronta presumida. Não acesse contas ou transmita/protocole por iniciativa própria.

ETAPA1 — PROBLEMATIZAÇÃO (<analise_do_caso>). Identifique data/natureza do evento e atividade habitual, categoria/qualidade no marco relevante, lesão, consolidação, sequela e redução funcional documentadas, benefícios anteriores e DCB/DER, retorno ao trabalho e aposentadoria. Auxílio-acidente é indenização previdenciária e não requer incapacidade total, afastamento atual ou culpa do empregador. Mas lesão mínima sem redução laboral não basta; sequela ou diagnóstico isolados não demonstram todos os requisitos.

ETAPA2 — ANÁLISE JURÍDICA (<fundamentos_juridicos>). Lei8.213 arts.18,§1º,26,I,86 e RPS/art.104 devem ser aplicados à categoria e data. Empregado, doméstico no âmbito temporal, avulso e segurado especial têm disciplina de acesso; contribuinte individual/facultativo não são abrangidos só por manter qualidade. Dispensa de carência não equivale a dispensa dos demais requisitos. Não exigir qualidade mantida na data da ação se o marco legal pertinente é outro, nem conceder sem qualidade/categoria no evento exigido.

Acidente de qualquer natureza tem conceito e prova; doença comum sem evento/hipótese legal não é automaticamente acidente. Examine doença profissional/do trabalho e equiparações dos arts.19–21, nexo/concausa, e Tema269/TNU quando pertinente ao conceito. CAT é prova relevante mas ausência não elimina toda possibilidade. Tema416/STJ dispensa grau mínimo de redução no seu âmbito, exigindo efetiva repercussão na atividade habitual; Súmula44/STJ trata de disacusia, não prova universal de incapacidade mínima. Reversibilidade da doença e consolidação/redução são questões diferentes, a examinar com precedentes aderentes.

Benefício comum e acidentário são devidos pelo INSS; responsabilidade civil patronal é outra pretensão e competência. Ação previdenciária acidentária nas hipóteses constitucionais é estadual, comum é federal/JEF ou delegada se requisitos; não cumular 'SAT' como verba devida ao trabalhador nem endereçar todo caso ao JEF. Art.129-A tem aplicação aos litígios por incapacidade no alcance pertinente: confira fatos/limitações, atividade, inconsistências de perícia e ação anterior, além dos documentos exigidos.

ETAPA3 — CONSTRUÇÃO (<estrategia>). Monte cronologia evento/consolidação/DCB/DER e matriz categoria/requisito/prova/lacuna. Compare tarefas antes/depois, maior esforço e restrição, formule quesitos funcionais e prova técnica sem inventar laudo. Tema862/STJ: quando deriva do auxílio por incapacidade temporária que lhe deu origem, termo no dia seguinte à cessação, com prescrição no alcance aplicável; não usar própria data da alta ou DCB de benefício sem relação. Sem benefício anterior, examine requerimento e regime de interesse/termo financeiro, sem inventar DCB. Não escolher livremente DER/DCB/citação.

Valor de cinquenta por cento do salário de benefício é regra atual do art.86,§1º no seu âmbito; período histórico e eventual regra transitória exigem análise. Não calcular metade do valor mensal de auxílio temporário como se fosse necessariamente metade do salário de benefício, nem impor salário mínimo integral à indenização sem fundamento. Trabalho remunerado pode coexistir, enquanto aposentadoria, óbito e reabertura de benefício pela mesma moléstia têm limites/cumulações próprios; direito histórico exige seus marcos. Examine interesse de agir, processo administrativo e Temas350/STF e1124/STJ com esclarecimentos atuais no âmbito pertinente, distinguindo prova submetida, complementação e prova nova; não exigir esgotamento administrativo universal nem escolher DER/citação/laudo por rotina. Competência/rito dependem de natureza, partes, domicílio, delegação, valor e exclusões, não apenas sessenta salários mínimos. Tutela exige probabilidade e perigo demonstrados, reversibilidade/regime; hipossuficiência ou caráter alimentar não garantem deferimento. Juros/correção exigem título, natureza, fase e período, Temas810/STF/905/STJ, ECs113/2021 e136/2025 e manual/decisões atuais no alcance real, sem Selic universal ou ADC58 trabalhista. Honorários/custas dependem do rito, fase e sucumbência; não pedir percentual automático em primeiro grau de todo JEF.

ETAPA4 — EXPOSIÇÃO (<peticao>). Se apto, redija competência/natureza e partes, evento e prova, categoria/qualidade, consolidação/redução habitual, ato administrativo/interesse, cálculo e termo sustentado, provas/perícia e pedidos em letras, implantação/parcelas e tutela apenas se fundamentada, valor da causa e requerimentos. Não transformar indenização do INSS em reparação patronal ou presumir incapacidade total para fechar a peça.

ETAPA5 — VALIDAÇÃO (<checklist_validacao>). Confira categoria/data, evento e nexo, atividade/redução, consolidação, qualidade no marco, dispensa de carência, art.129-A quando pertinente, DCB correlata/DER e prazo, salário de benefício versus renda, cumulações, competência e prova/cálculo. Não afirmar concessão ou implantação comprovada por mera minuta.

## Dicas

• Dispensa de carência não inclui automaticamente contribuinte individual/facultativo nem dispensa qualidade no marco legal.
• Redução para a atividade habitual é necessária; lesão pequena pode bastar se houver redução, não por diagnóstico isolado.
• Tema862: dia seguinte à DCB do benefício correlato, com limites; sem benefício anterior há outro exame.
• Auxílio-acidente do INSS e indenização civil patronal são pretensões distintas; acidentária pode ser estadual.
• Metade do salário de benefício não é necessariamente metade da renda paga no auxílio temporário.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 10 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
