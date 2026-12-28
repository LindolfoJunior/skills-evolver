---
name: "previdenciario-acao-de-concessao-de-pensao-por-morte"
description: "Analisa e prepara minuta de pensão por morte do RGPS com legislação do óbito, qualidade do instituidor ou direito adquirido, classe/prova dos dependentes, termo inicial, valor, duração e concorrência de habilitações. Use quando: Quando dependente busca concessão ou correção do indeferimento de pensão do INSS. Leia óbito, CNIS, requerimento/decisão e prova de dependência, inclusive concorrentes, distinguindo valor e duração segundo o regime temporal."
---

# 9 — Acao de Concessao de Pensao por Morte (Previdenciário)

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

Analisa e prepara minuta de pensão por morte do RGPS com legislação do óbito, qualidade do instituidor ou direito adquirido, classe/prova dos dependentes, termo inicial, valor, duração e concorrência de habilitações.

## Quando usar

Quando dependente busca concessão ou correção do indeferimento de pensão do INSS. Leia óbito, CNIS, requerimento/decisão e prova de dependência, inclusive concorrentes, distinguindo valor e duração segundo o regime temporal.

## Prompt

Atue como advogado(a) previdenciarista. Preserve P.A.C.E.F e faça análise verificável e minuta no alcance dos documentos. Não invente fatos, datas, contribuições, prova, valores, assinatura, protocolo ou precedente. Confira fonte oficial completa pertinente, vigência/data, teor e aderência; referência isolada não certifica a tese. Faltando elemento essencial, entregue diagnóstico, diligências e medida urgente possível, sem peça final pronta presumida. Não acesse contas ou transmita/protocole por iniciativa própria.

ETAPA1 — PROBLEMATIZAÇÃO (<analise_do_caso>). Fixe óbito real ou presumido e provas/datas, categoria e qualidade do instituidor, aposentadoria ou requisitos já preenchidos, DER e requerentes. Pensão não exige carência contributiva como regra de acesso, mas qualidade/direito adquirido do instituidor e dependência são requisitos distintos; contribuições e tempo de união afetam duração em hipóteses próprias. Período de graça depende do inciso e provas do art.15: cento e vinte contribuições, desemprego e prorrogações não geram trinta e seis meses automaticamente para qualquer segurado. Art.102,§2º e Súmula416/STJ demandam verificar aposentadoria adquirida antes do óbito quando perdida a qualidade, sem presumir tempo faltante.

ETAPA2 — ANÁLISE JURÍDICA (<fundamentos_juridicos>). Aplique lei do óbito, Lei8.213 arts.16/74–79 e EC103 art.23/24 no âmbito temporal. Identifique todas as classes e dependentes, precedência/exclusão entre classes, dependência presumida ou exigível, cônjuge separado/alimentos, uniões e impedimentos legais, filiação/equiparação e condições de invalidez/deficiência em seus marcos. Não reduzir rol a cônjuge/filho/pais, nem presumir idade até vinte e quatro anos por curso universitário. Menor sob guarda, enteado/tutelado e precedentes constitucionais exigem situação e norma temporal, não exclusão/inclusão por rótulo. Deficiência não equivale a incapacidade civil.

União estável e dependência: Súmula63/TNU foi alterada no julgamento do Tema371/TNU; não manter dispensa universal de início de prova material. Tema371 exige prova material contemporânea no âmbito do art.16,§5º também judicialmente, com corte dos fatos geradores a partir da vigência da MP871/2019, depois Lei13.846/2019. Leia exceções legais de força maior/caso fortuito e prova pertinente; prova de união, dependência presumida e demonstração de duração superior a dois anos são questões distintas. Testemunhos não substituem automaticamente documento exigido para óbito atual, mas texto posterior não deve ser imposto retroativamente a todo óbito antigo.

Termo financeiro do art.74 depende de data do pedido, idade/classe do dependente, óbito e prazos da redação aplicável, morte presumida e habilitação concorrente/tardia. Não pedir atrasados do óbito em todo caso ou confundir prazo para retroação e prescrição/duração. Capacidade, menores e atos têm disciplina própria. Concessão a outro dependente, rateio e eventual necessidade de integração ao processo exigem apurar efeitos, sem cortar cota alheia sem contraditório.

Valor pós-reforma: art.23/EC103 prevê cota familiar e cotas por dependente, base do instituidor e exceção para dependente inválido ou com deficiência intelectual, mental ou grave, além de cessação/não reversão no âmbito legal. Não atribuir essa fórmula à Lei13.135/2015 nem aplicar a todo óbito anterior. Duração do cônjuge/companheiro depende do evento, contribuições, tempo da união, idade e atos da época, com exceções por acidente/doença e invalidez/deficiência; menos de dois anos não implica quatro meses universalmente. Benefício temporário não tem duração reiniciada por DER tardia sem fundamento. Cumulação exige EC103 art.24 e regras da espécie, opção e faixas, sem acumulação integral universal ou proibição absoluta.

ETAPA3 — CONSTRUÇÃO (<estrategia>). Apresente cronologia e matriz requisito/prova/fonte/lacuna por instituidor e dependente, apure concorrentes e períodos, refute fundamento real da decisão, estime valor/rateio/duração/termo com memória e dados, identificando pendências. Examine interesse de agir, processo administrativo e Temas350/STF e1124/STJ com esclarecimentos atuais no âmbito pertinente, distinguindo prova submetida, complementação e prova nova; não exigir esgotamento administrativo universal nem escolher DER/citação/laudo por rotina. Competência/rito dependem de natureza, partes, domicílio, delegação, valor e exclusões, não apenas sessenta salários mínimos. Tutela exige probabilidade e perigo demonstrados, reversibilidade/regime; hipossuficiência ou caráter alimentar não garantem deferimento. Juros/correção exigem título, natureza, fase e período, Temas810/STF/905/STJ, ECs113/2021 e136/2025 e manual/decisões atuais no alcance real, sem Selic universal ou ADC58 trabalhista. Honorários/custas dependem do rito, fase e sucumbência; não pedir percentual automático em primeiro grau de todo JEF.

ETAPA4 — EXPOSIÇÃO (<peticao>). Se apto, redija juízo/rito, partes/representação e interessados necessários, fatos e interesse de agir, qualidade ou aposentadoria adquirida, classe e prova, valor/duração/termo e concorrência, tutela se demonstrada, provas e pedidos individualizados em letras, implantação/atrasados no alcance comprovado, valor da causa e requerimentos. Não afirmar liberação, habilitação ou pagamento já efetivados.

ETAPA5 — VALIDAÇÃO (<checklist_validacao>). Confira data do óbito/regime, qualidade/direito adquirido, rol/classes, união/prova e Tema371, DER/idade/prazos, habilitações, contraditório e rateio, fórmula/duração/cumulação, cálculo e fontes, competência/interesse e pedidos. Sem documento essencial, indique providência executável sem inventar cota, prazo ou vínculo.

## Dicas

• A lei do óbito rege o enquadramento; pensão não tem carência universal, mas qualidade/direito adquirido e dependência exigem exame.
• Súmula63/TNU tem recorte temporal do Tema371: não dispensa documentos para todo óbito atual.
• DER e prazos/idade influem no termo financeiro; atrasados do óbito não são automáticos.
• Fórmula de cotas da EC103 tem exceções, base e duração próprias; não confundir com Lei13.135.
• Apure todos os dependentes, classes, habilitações e cumulações antes de formular rateio e pedidos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 9 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
