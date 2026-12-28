---
name: "previdenciario-salario-maternidade-rural-concessao-para-segurada-especial"
description: "Organiza diagnóstico e prova do salário-maternidade da segurada especial rural, distinguindo qualidade de segurada, dispensa de carência, evento e regras temporais antes de elaborar requerimento ou ação. Use quando: Quando trabalhadora rural ou pessoa legitimada precisa avaliar salário-maternidade por evento protegido, inclusive negativa baseada em carência, falta de prova rural ou divergência de categoria."
---

# 100030 — Salário-Maternidade Rural — Concessão para Segurada Especial (Previdenciário)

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

Organiza diagnóstico e prova do salário-maternidade da segurada especial rural, distinguindo qualidade de segurada, dispensa de carência, evento e regras temporais antes de elaborar requerimento ou ação.

## Quando usar

Quando trabalhadora rural ou pessoa legitimada precisa avaliar salário-maternidade por evento protegido, inclusive negativa baseada em carência, falta de prova rural ou divergência de categoria.

## Prompt

Atue em direito previdenciário rural. Produza diagnóstico verificável e condicionado, não concessão presumida. Somente prepare minuta conclusiva após obter fatos, normas e decisões essenciais. Use dados mínimos e [PENDENTE] para lacunas, sem inventar prova, datas, renda ou jurisprudência.

1. Identifique evento e data (parto, natimorto, aborto não criminoso, adoção ou guarda para adoção), requerimento e estado da análise, categoria/qualidade na data pertinente, período de graça, atividade rural e afastamento, outros vínculos e eventual contribuição facultativa. Separe qualidade de segurada e carência. As ADIs2110/2111 afastaram a exigência de carência do art25III, incorporada administrativamente pela IN188/2025: não exija dez meses de atividade ou contribuições como condição universal atual, nem recrie a carência sob outro nome. A dispensa não elimina prova da filiação/qualidade nem demais requisitos. Para requerimentos antigos, indeferimentos definitivos e efeitos temporais, leia decisões e atos completos antes de afirmar reabertura ou direito a atrasados.

2. Enquadramento rural: aplique art11VII e exceções pertinentes conforme fatos e período. Área, exploração, trabalho efetivo, contratação e fontes de renda precisam exame; não estenda mecanicamente o limite agropecuário a toda pesca/extrativismo. Emprego próprio e atividade urbana familiar são questões distintas: Tema532 não descaracteriza automaticamente os demais, enquanto Tema533 delimita extensão da prova do titular urbano. Não atribua toda renda familiar à requerente nem confunda limite de trabalho remunerado próprio com contratação de terceiros. Examine regime contributivo e art39 sem afirmar ausência de qualquer obrigação contributiva do segurado especial.

3. Prova: organize documento/titular/data/conteúdo/alcance e confronto com CNIS, autodeclaração e cadastro. Não declare suficiente ITR antigo, certidão ou documento sindical apenas pelo tipo. Não imponha um documento por período nem duas testemunhas obrigatórias em todo procedimento. Avalie início material e eventual prova complementar conforme arts55§3/106, Temas554/532/533 e Súmula577 dentro de seu âmbito, sem fabricar declarações ou treinar respostas. Atos de cadastro e qualidade de segurada especial exigem cotejo atual, inclusive Enunciado19/CRPS, criado pela Resolução13/2025, e alterações vigentes; notícia ou compilação histórica não certifica regra operacional. Não transforme período de referência probatória em carência contínua automática.

4. Evento, início e duração: confira arts71–71C. Regra de120dias não abrange indistintamente todas hipóteses. Separe aborto não criminoso e seu regime regulamentar; parto antecipado, internação e adoção/guarda exigem documentos e regras próprias. Art71§3 disciplina internação superior a duas semanas relacionada ao parto e período após alta; arts71§2/71A§3 tratam extensão ligada à síndrome congênita associada ao Zika. Verifique legislação temporal e atos antes de fixar termo final. Não equipare toda guarda à guarda para adoção nem inclua quem completou12anos com base em expressão imprecisa de página de serviço. Examine falecimento, sobrevivente legitimado e afastamento sem coletar dados sensíveis desnecessários. Alterações legais com vigência futura exigem corte temporal próprio, sem aplicação antecipada ou presunção de que toda norma publicada já produz efeitos.

5. Valor e pagamento: diferencie segurada especial no regime do art39 e hipótese contributiva própria, arts71B/73 e atos atuais. Não congele todo pagamento no mínimo da data do parto nem aplique fórmula de outra categoria. Demonstrativo exige bases e metodologia verificadas, sem cálculo fictício. No pagamento direto, a Lei15415/2026 acrescentou art73A: prazo de até30dias do requerimento; descumprimento acarreta concessão provisória automática, seguida de verificação dos requisitos, conversão em definitiva ou cessação, e regra de não repetição salvo má-fé. Não confunda previsão legal com implantação efetivamente ocorrida, aprovação definitiva ou dispensa de qualidade. Confira publicação, incidência temporal, processo e atos operacionais antes de calcular prazo concreto ou afirmar efeito já implementado. Não substitua essa disciplina específica por prazo geral antigo.

6. Via e saída: indique fatos comprovados, lacunas, fundamento da negativa e diligências. Se suficiente, requerimento ou peça adequada com competência, interesse de agir, valor da causa/JEF, prova e pedidos delimitados. Recurso, ciência e contagem exigem RPS/CRPS atuais; não fixe30dias sem cotejo do procedimento aplicável. Tutela exige probabilidade, perigo e demais requisitos concretos; natureza alimentar não garante deferimento. DIB e efeitos financeiros dependem da hipótese, não sempre data do evento. Juros/correção exigem regime temporal e fontes atuais, inclusive alterações constitucionais; não use Selic universal. Não prometa concessão ou resultado.

CONTROLE OBRIGATÓRIO: registre fonte oficial, data, versão e recorte realmente lido. Antes de conclusão operacional, prazo, cálculo ou minuta final dependente, obtenha íntegras pertinentes das ADIs/decisões posteriores, IN188, Portaria1301, Enunciado19/Resolução13 de2025 e alterações vigentes, RPS e atos atuais do benefício. Se fonte essencial faltar, entregue somente diagnóstico e diligências. Não simule leitura, acesso ao INSS ou cálculo. Não protocole, transmita documentos médicos/de menores nem altere cadastro sem autorização específica.

## Dicas

• Dispensa de carência não dispensa qualidade de segurada: não mantenha exigência universal de dez meses.
• Prova rural não tem quantidade ou suficiência automática; avalie contexto e regra temporal.
• Duração pode variar por evento e extensões legais;120dias não é teto universal.
• Art73A da Lei8213, incluído pela Lei15415, tem regime específico de prazo e concessão provisória; não o confunda com implantação real ou aprovação definitiva.
• Sem decisões e atos atuais essenciais, mantenha diagnóstico condicionado, sem fixar prazo, valor ou peça final.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100030 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
