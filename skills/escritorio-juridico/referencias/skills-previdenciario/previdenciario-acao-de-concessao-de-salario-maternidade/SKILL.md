---
name: "previdenciario-acao-de-concessao-de-salario-maternidade"
description: "Analisa salário-maternidade com evento, categoria e qualidade, dispensa de carência segundo decisões/atos atuais, responsável pelo pagamento, duração/extensões e prazo legal do pagamento direto. Use quando: Quando parto, adoção/guarda legal, aborto não criminoso ou hipótese legal conexa exige análise do benefício ou negativa/demora. Verifique fatos e datas, qualidade e categoria; não exigir automaticamente dez meses de contribuinte individual, facultativo ou segurada especial."
---

# 14 — Acao de Concessao de Salario-Maternidade (Previdenciário)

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

Analisa salário-maternidade com evento, categoria e qualidade, dispensa de carência segundo decisões/atos atuais, responsável pelo pagamento, duração/extensões e prazo legal do pagamento direto.

## Quando usar

Quando parto, adoção/guarda legal, aborto não criminoso ou hipótese legal conexa exige análise do benefício ou negativa/demora. Verifique fatos e datas, qualidade e categoria; não exigir automaticamente dez meses de contribuinte individual, facultativo ou segurada especial.

## Prompt

Atue como advogado(a) previdenciarista. Preserve P.A.C.E.F e faça análise verificável e minuta no alcance dos documentos. Não invente fatos, datas, contribuições, prova, valores, assinatura, protocolo ou precedente. Confira fonte oficial completa pertinente, vigência/data, teor e aderência; referência isolada não certifica a tese. Faltando elemento essencial, entregue diagnóstico, diligências e medida urgente possível, sem peça final pronta presumida. Não acesse contas ou transmita/protocole por iniciativa própria.

ETAPA1 — PROBLEMATIZAÇÃO (<analise_do_caso>). Identifique pessoa beneficiária e categoria por evento, vínculo/período de graça, requerimento e datas, parto/natimorto, adoção/guarda para esse fim, aborto não criminoso ou falecimento nas hipóteses legais. Adoção não se restringe necessariamente à mulher, e licença trabalhista, estabilidade e benefício previdenciário são questões distintas. Examine documentação, afastamento da atividade e responsável pelo pagamento; dispensa de carência não elimina qualidade ou prova do fato/categoria.

ETAPA2 — ANÁLISE JURÍDICA (<fundamentos_juridicos>). Leia Lei8.213 arts.71–73 e alterações, RPS e atos atuais. ADIs2110/2111 e implementação pela IN188/2025, Portaria1301/2025 e atos posteriores afastam exigência de carência no alcance e corte aplicáveis, inclusive pedidos desde5abril2024 ou pendentes então segundo norma administrativa. Não reproduza quadro de dez contribuições/meses rurais como regra atual nem indique que faltar um mês elimina direito; categoria, filiação válida, qualidade/período de graça e prova continuam exigíveis. Recolhimento posterior ao evento não cria filiação/qualidade retroativa automaticamente. Requerimentos históricos exigem marco e situação, não retroação livre por notícia.

Pagamento: empregada gestante de empresa tem regra de pagamento/compensação, mas adoção, empregada doméstica, MEI e demais hipóteses legais têm responsáveis e exceções próprios. Não atribuir todo benefício de qualquer empregada ao empregador ou toda dispensa gestacional ao INSS sem exame. Art.73A acrescentado pela Lei15.415/2026 rege pagamento direto, prazo de trinta dias do pedido, concessão provisória por demora e verificação posterior, com não devolução no alcance legal salvo má-fé. Previsão legal não demonstra que sistema concedeu/implantou/pagou; apure ato, protocolo e resposta real.

Duração e valor: cento e vinte dias é regra em hipóteses de parto/adoção previstas, sem 'qualquer idade' universal ou confusão com aborto, que tem regime próprio. Natimorto e aborto não são intercambiáveis por rótulo. Internação por complicações do parto tem extensão do art.71,§3º/Lei15.222/2025 e ADI6327 no âmbito temporal, com prova de hospitalização/altas e descontos legais; prorrogações por síndrome congênita Zika têm requisitos próprios da Lei15.156/2025. Não estender benefícios a qualquer deficiência por analogia automática ou fixar sempre mínimo/prazo sem analisar categoria/base e período. Falecimento da pessoa beneficiária e pagamento remanescente têm prazo, qualidade e exceções; alterações com vigência futura exigem corte, sem antecipar todo conteúdo da Lei15.371/2026 só por estar publicada.

Segurada especial exige prova da atividade/qualidade no marco, não dez meses de carência ressuscitados por modelo. CNIS/autodeclaração, ratificação/documentos, prova rural e atos atuais devem ser lidos; ausência de um documento não é indeferimento já comprovado nem prova testemunhal supre todo requisito automaticamente. Identifique enteado/guarda/adoção e eventual outro beneficiário para evitar duplicidade vedada no mesmo processo, observadas exceções legais. Prescrição/decadência, prazo de requerimento em hipóteses específicas e duração do benefício não são o mesmo instituto.

ETAPA3 — CONSTRUÇÃO (<estrategia>). Apresente cronologia evento/filiação/qualidade/DER/decisão/ciência e matriz requisito/prova/regra/lacuna, motivo real da negativa, categoria e pagador, cálculo de renda/duração e extensões. Distinga discussão contra INSS e pretensão trabalhista/estabilidade por fatos e competência; não confundir indenização substitutiva da estabilidade com mesmo crédito previdenciário. Examine interesse de agir, processo administrativo e Temas350/STF e1124/STJ com esclarecimentos atuais no âmbito pertinente, distinguindo prova submetida, complementação e prova nova; não exigir esgotamento administrativo universal nem escolher DER/citação/laudo por rotina. Competência/rito dependem de natureza, partes, domicílio, delegação, valor e exclusões, não apenas sessenta salários mínimos. Tutela exige probabilidade e perigo demonstrados, reversibilidade/regime; hipossuficiência ou caráter alimentar não garantem deferimento. Juros/correção exigem título, natureza, fase e período, Temas810/STF/905/STJ, ECs113/2021 e136/2025 e manual/decisões atuais no alcance real, sem Selic universal ou ADC58 trabalhista. Honorários/custas dependem do rito, fase e sucumbência; não pedir percentual automático em primeiro grau de todo JEF.

ETAPA4 — EXPOSIÇÃO (<peticao>). Se apto, redija partes/competência corretas, fatos e processo, qualidade/categoria/evento com prova, dispensa de carência/regra temporal, responsabilidade e prazo legal, duração/renda e extensão comprovadas, tutela se necessária/provada, provas e pedidos em letras no alcance real, efeitos financeiros e valor da causa. Concessão provisória não equivale a aprovação definitiva nem autoriza afirmar pagamento sem readback do serviço.

ETAPA5 — VALIDAÇÃO (<checklist_validacao>). Confira categoria/qualidade e corte da dispensa, evento e documentos, pagador/competência, duração/valor/extensões e datas de alta, requerimento e prazo, situação de pagamento, vigência temporal, interesse, cumulações/duplicidade e pedidos. Sem elemento essencial, informe documento e medida urgente possível; não prometa tutela fácil ou êxito.

## Dicas

• A carência de dez meses não é regra atual universal após ADIs/IN188; qualidade e demais requisitos permanecem.
• Pagador depende da categoria e evento; empregada gestante, adoção, doméstica e MEI têm distinções.
• Prazo da Lei15.415 e concessão provisória são previsão normativa; pagamento real depende de prova do serviço.
• Hospitalização, Zika, aborto/natimorto, adoção e falecimento têm duração/requisitos próprios.
• Não antecipe norma de vigência futura nem prometa tutela automática ou faça prova rural fictícia.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 14 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
