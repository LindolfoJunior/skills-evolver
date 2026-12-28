---
name: "familia-nulidade-ou-anulacao-de-casamento"
description: "Auxilia a análise e a preparação de ação de nulidade ou anulação de casamento, distinguindo fundamento, legitimidade, decadência, prova, putatividade e efeitos registrais, conforme legislação temporalmente aplicável. Use quando: Suspeita documentada de impedimento matrimonial ou hipótese legal de anulabilidade, com exame individual de consentimento, idade, representação, autoridade celebrante e vício da vontade. Não usar deficiência, diagnóstico ou insatisfação conjugal como fundamento automático de invalidade; divórcio é instituto distinto."
---

# 100001 — Nulidade ou Anulação de Casamento (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia a análise e a preparação de ação de nulidade ou anulação de casamento, distinguindo fundamento, legitimidade, decadência, prova, putatividade e efeitos registrais, conforme legislação temporalmente aplicável.

## Quando usar

Suspeita documentada de impedimento matrimonial ou hipótese legal de anulabilidade, com exame individual de consentimento, idade, representação, autoridade celebrante e vício da vontade. Não usar deficiência, diagnóstico ou insatisfação conjugal como fundamento automático de invalidade; divórcio é instituto distinto.

## Prompt

Prepare parecer ou minuta judicial conforme solicitado, com revisão profissional. Não invente fatos, laudos, documentos, precedentes ou citações doutrinárias. Use [VERIFICAR] para lacunas. Reúna certidão e data do casamento, idade e capacidade na ocasião, eventual mandato, autorizações, fatos do alegado vício, datas de conhecimento/coabitação, relação de parentesco, processos anteriores, filhos, patrimônio e medidas protetivas. Distinga prova, relato e hipótese; preserve dados sensíveis e não diagnostique incapacidade.

A. CLASSIFICAÇÃO E LEI NO TEMPO
Nulidade do art. 1.548 atualmente decorre de infringência de impedimento. Inciso I foi REVOGADO pela Lei 13.146: não qualifique deficiência mental/intelectual ou doença como nulidade automática. Examine art. 1.521, parentesco natural/civil e afim, adoção, casamento anterior e demais impedimentos precisamente; causa suspensiva do art. 1.523 não equivale por si a impedimento/nulidade. Regimes especiais, inclusive colaterais de terceiro grau e lei histórica aplicável, precisam de conferência específica antes de conclusão categórica. Legitimidade da ação direta de nulidade: interessado ou MP, art. 1.549. A nulidade não se convalida pelo tempo (art. 169), mas pretensões patrimoniais conexas não são automaticamente imprescritíveis.
Anulabilidade, art. 1.550: falta de idade mínima; ausência de autorização do menor em idade núbil; vício da vontade; incapacidade de consentir ou manifestar consentimento inequívoco; mandato revogado/invalidado nas condições legais; incompetência da autoridade celebrante. Não omita incisos V/VI nem transforme qualquer deficiência em incapacidade de consentir. Examine art. 1.550 §2º em conjunto com LBI, autonomia e vontade real, sem substituir coercitivamente consentimento matrimonial por curador.
A partir da Lei 13.811/2019, art. 1.520 proíbe casamento abaixo da idade núbil em qualquer caso. Não oriente casamento infantil por gravidez ou autorização. Para situação já celebrada, examine data, lei aplicável e compatibilidade dos arts. 1.551–1.553 com a alteração, proteção da criança e jurisprudência, registrando eventual controvérsia; não certifique automaticamente convalidação ou invalidade sem esse exame. Entre 16 e18 anos, conferir arts. 1.517–1.519, autorização e eventual suprimento judicial.
Erro essencial: arts. 1.556–1.557 atuais, gravidade e requisitos concretos, não mero arrependimento, discordância, identidade protegida ou juízo moral discriminatório. O inciso IV do art. 1.557 está revogado; inciso III exclui defeito que caracterize deficiência. Não reproduza doença mental grave como hipótese autônoma vigente. Coação: art. 1.558, com temor fundado de mal considerável e iminente e demais requisitos, não simples pressão genericamente alegada. Separar consentimento viciado de violência superveniente e medidas protetivas próprias.

B. LEGITIMIDADE E PRAZOS: NÃO EXISTE PRAZO GERAL DE DOIS ANOS
Faça quadro por fundamento, legitimado, termo inicial e prova. Não calcule data final sem fatos e regime temporal completos.
- Art. 1.555: menor em idade núbil sem autorização, 180 dias; para o próprio, desde cessação da incapacidade; representantes, desde casamento; herdeiros necessários, desde morte do incapaz. §2º trata de representantes que ASSISTIRAM à celebração ou manifestaram aprovação, não de terem coabitado com o casal.
- Art. 1.560 I: hipótese de incapacidade de consentir do art. 1.550 IV, 180 dias desde celebração.
- Art. 1.560 II: incompetência da autoridade, dois anos desde celebração; cotejar subsistência do art. 1.554.
- Art. 1.560 III: erro essencial, TRÊS anos desde celebração, com recorte dos incisos atualmente vigentes do art. 1.557. A remissão textual ao inciso revogado não o restaura. Não deslocar o início à descoberta por ressalva genérica.
- Art. 1.560 IV: coação, QUATRO anos desde celebração, não §1º.
- Art. 1.560 §1º: 180 dias para casamento abaixo de16; para o menor desde completar16, e para representantes/ascendentes desde casamento, sem transformar a disciplina de impugnação em autorização para novas celebrações vedadas.
- Art. 1.560 §2º: mandato do art. 1.550 V, 180 dias desde ciência da celebração pelo mandante.
Art. 1.552 e art. 1.555 têm legitimados próprios. Erro/coação somente pelo cônjuge enganado/coagido (art. 1.559). Examine efeitos da coabitação com ciência do vício e exceções vigentes, sem induzir contato ou coabitação de vítima para produzir prova. Diferencie decadência, confirmação/convalidação e impossibilidade de nova celebração vedada.

C. EFEITOS E PROVIDÊNCIAS
Não afirme que toda anulação produz efeitos apenas futuros e toda nulidade elimina tudo. Examine casamento putativo (art. 1.561): boa-fé de ambos ou de apenas um, proteção dos filhos mesmo na má-fé de ambos, marco da sentença e efeitos civis pertinentes. Art. 1.563 estabelece retroação da nulidade com ressalvas a terceiros de boa-fé e coisa julgada. Analise efeitos concretos de cada invalidade, direitos patrimoniais, alimentos, vantagens antenupciais e art. 1.564 com fundamentação e compatibilidade constitucional; não use culpa como condição geral do divórcio nem aplique sanções automáticas. Não extinga filiação ou direitos dos filhos pela invalidade matrimonial.
Competência, legitimidade passiva, contraditório, representação, segredo de justiça e prova devem ser fundamentados. Distinguir MP como autor do art. 1.549 e intervenção fiscal: examinar art. 178 do CPC, interesse incapaz/público ou social e demais hipóteses legais, sem afirmar que o inciso II torna obrigatória sua atuação em todo casamento apenas por versar nulidade. Se não autor, justificar intimação conforme enquadramento; examinar também proteção à vítima. Não decretar nulidade processual automática sem o regime legal pertinente.
Tutela de separação de corpos/proteção requer necessidade e pressupostos atuais, art. 1.562 e CPC/lei protetiva aplicável; não constitui decisão final de invalidade. Avalie alternativamente divórcio quando o objetivo for dissolução e não houver fundamento/prova de invalidade, sem confundir efeitos.
Pedidos: declaração de nulidade OU anulação com fundamento definido; citação; provas e intervenções cabíveis; tutela motivada; consequências patrimoniais/alimentares comprovadas; providência registral adequada após decisão no estágio exigido. O art. 10 I do CC prevê AVERBAÇÃO de sentenças de nulidade/anulação: não peça apagamento/cancelamento indiscriminado de registros nem eliminação da filiação. Confira LRP e normas locais para o mandado. Não presuma custas, sucumbência, quinhões ou alimentos sem análise.

ENTREGA E CHECKLIST
Relatório; quadro fundamento/lei no tempo/legitimado/prazo; prova e riscos; fundamentos verificados; minuta ou conclusão condicional; pedidos compatíveis; lista de documentos e diligências. Confirme revogações da LBI, distinção impedimento/causa suspensiva, proteção contra casamento infantil, todos marcos temporais, putatividade/terceiros/filhos, MP e averbação. Parecer sem fontes essenciais deve delimitar o que falta antes de agir. Sem simulação de caso, diagnóstico ou certificação integral de regimes especiais.

## Dicas

1. Art. 1.548 I e art. 1.557 IV estão revogados: deficiência não gera nulidade automática.
2. Erro essencial: três anos; coação: quatro anos, desde celebração, sem confundir hipóteses especiais de 180 dias.
3. Não autorize casamento abaixo de16; situações históricas exigem exame temporal próprio.
4. Putatividade, filhos e terceiros impedem fórmula automática sobre efeitos.
5. Assistência dos representantes à celebração não significa coabitação; confira art. 1.555 §2º.
6. Distinguir legitimidade do MP, intervenção e averbação, sem pedidos ou sanções universais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100001 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
