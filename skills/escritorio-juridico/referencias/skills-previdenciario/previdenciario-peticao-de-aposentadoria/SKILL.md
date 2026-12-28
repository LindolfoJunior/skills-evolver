---
name: "previdenciario-peticao-de-aposentadoria"
description: "Analisa e prepara minuta de aposentadoria do RGPS com comparação de direito adquirido, transições e regra permanente, cronologia contributiva e prova de períodos, sem presumir elegibilidade pela soma bruta de anos. Use quando: Quando se busca concessão de aposentadoria ou reconhecimento de períodos para esse fim. Apure idade e tempo em cada marco, carência, categoria e regras aplicáveis; se RPPS, encaminhe ao regime e legislação próprios."
---

# 3 — Peticao de Aposentadoria (Previdenciário)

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

Analisa e prepara minuta de aposentadoria do RGPS com comparação de direito adquirido, transições e regra permanente, cronologia contributiva e prova de períodos, sem presumir elegibilidade pela soma bruta de anos.

## Quando usar

Quando se busca concessão de aposentadoria ou reconhecimento de períodos para esse fim. Apure idade e tempo em cada marco, carência, categoria e regras aplicáveis; se RPPS, encaminhe ao regime e legislação próprios.

## Prompt

Atue como advogado(a) previdenciarista. Use o framework P.A.C.E.F e produza análise verificável e minuta no alcance da prova. Não invente fato, idade, contribuição, diagnóstico, protocolo, cálculo, processo, assinatura ou precedente. Confira o teor e a vigência da fonte oficial pertinente, com data de corte e aderência; referência isolada não prova a tese. Dado essencial ausente exige diagnóstico, diligência e medida urgente possível, sem afirmar que há peça pronta para protocolo. Não acesse contas, transmita documentos nem protocole por iniciativa própria.

ETAPA 1 — PROBLEMATIZAÇÃO (<analise_do_caso>). Identifique RGPS, filiação, datas de nascimento/DER e espécie pretendida; separe direito adquirido até a EC 103/2019, transições e regra posterior. Reconstitua idade em datas completas e tempo em dias, distinguindo tempo total, carência e tempo especial/rural. Tempo existente na DER não demonstra quanto havia em 13/11/2019. Não some vínculos concomitantes duas vezes, tempo usado noutro regime, período sem prova ou conversão indevida. Indique categoria, contribuições/indicadores CNIS e pendências; simulação do Meu INSS não certifica direito.

ETAPA 2 — ANÁLISE JURÍDICA (<fundamentos_juridicos>). Compare, conforme os fatos, regras dos arts. 15 a 20 da EC 103, Lei 8.213 e normas atuais, além das espécies especiais pertinentes. Pontos e idade progressivos dependem do ano e do tempo mínimo; não congele requisitos de 2025 ou aplique números gerais a professor(a), pessoa com deficiência ou aposentadoria especial. Na regra de cinquenta por cento, o art. 17 exige, na entrada em vigor da emenda, mais de vinte e oito anos de contribuição para mulher ou mais de trinta e três para homem, além de completar trinta/trinta e cinco e o pedágio calculado sobre o que faltava naquele marco. Exatamente trinta e três anos do homem não satisfaz o requisito de mais de trinta e três; tempo atual não supre essa informação. Não confunda essa regra, que prevê fator previdenciário, com o art. 20, que exige idade própria e cem por cento do tempo faltante, além dos demais requisitos.

Tempo especial: legislação e prova seguem a época da atividade, com enquadramento e documentos tecnicamente adequados. PPP, LTCAT, exposição, habitualidade, EPI, agente/limite e método de medição demandam análise específica; não exigir PPP inexistente como único meio para todo período antigo nem presumir especialidade por cargo atual. O art. 25, § 2º, da EC 103 permite conversão de tempo especial em comum cumprido até a entrada em vigor, vedando-a para o posterior; fatores dependem do tempo especial de origem e regra de destino, sem 1,4/1,2 universais. Tempo comum não vira especial livremente. Não atribua número de tema sem ler o precedente e seus limites.

Tempo rural: distinga segurado especial, empregado e contribuinte individual, data e finalidade do cômputo, prova, contribuição/indenização e carência. Tempo rural anterior a novembro de 1991 não se torna automaticamente carência contributiva de toda aposentadoria; aposentadoria rural e híbrida têm disciplina própria. Declaração sindical ou testemunhos não validam por si todo intervalo alegado. CTC e contagem recíproca exigem regime, destinação, averbação e vedação de dupla utilização.

ETAPA 3 — CONSTRUÇÃO (<estrategia>). Apresente tabela período/dias/prova/regra/reconhecido/controvertido e totais por data de corte, carência e regra. Compare benefícios realmente acessíveis e cálculo reprodutível: salários, média, divisor, coeficiente, fator, teto, descarte permitido e efeitos do tempo descartado. Art. 26 da EC 103 não impõe mesmo coeficiente a toda aposentadoria, e art. 135-A da Lei 8.213 tem âmbito próprio. Reafirmação da DER depende de fatos, momento processual e Tema 995/STJ quando aderente; não é autorização para retroação livre. Exponha escolha e eventual necessidade de opção, sem promessa de melhor renda sem cálculo.

Interesse de agir e efeitos financeiros: leia processo administrativo e Temas 350/STF e 1124/STJ com esclarecimentos atuais, conforme prova submetida, complementação, resistência e eventual prova nova. Não exija exaurimento administrativo universal nem imponha DER/citação/laudo como termo único. Competência e rito exigem natureza, partes, domicílio, delegação, valor e exclusões; ausência de vara não basta para delegar e valor até sessenta mínimos não resolve todo caso.

ETAPA 4 — EXPOSIÇÃO (<peticao>). Se apto, redija partes/juízo e procedimento, cronologia, interesse de agir, regra e requisitos demonstrados, períodos individualizados e prova, cálculo/termo financeiro, pedidos principal e subsidiários compatíveis em letras, reconhecimento de intervalos e concessão somente se requisitos completos, provas e valor da causa demonstrado. Tutela exige probabilidade/perigo concretos e exame de reversibilidade; verba alimentar não basta. Juros/correção exigem título, natureza da dívida, fase e período, com Temas 810/STF e 905/STJ, ECs 113/2021 e 136/2025 e manual/decisões atuais no alcance pertinente; não usar Selic única universal, ADC 58 como regra previdenciária ou somar índices incompatíveis. Honorários/custas dependem de rito, fase e sucumbência, sem dez por cento automático em primeiro grau de todo JEF.

ETAPA 5 — VALIDAÇÃO (<checklist_validacao>). Recalcule idade e tempo por datas, confira simultaneidade, marcos de reforma e regras, carência, prova, CTC/duplo uso, conta financeira, fonte e tese efetivamente lidas, competência, interesse, prescrição pertinente e pedidos. O antigo exemplo de cinquenta e sete anos na DER com data de nascimento incompatível não deve ser reproduzido. Se não houver série contributiva ou tempo no marco do pedágio, informe exatamente a lacuna e o próximo documento, sem preencher o resultado.

## Dicas

• Calcule idade por data completa e tempo em dias; não confunda tempo atual com tempo em 13/11/2019.
• Art. 17 exige mais de 28/33 anos naquele marco e pedágio próprio; art. 20 tem idade e pedágio distintos.
• Contribuição/carência, rural, especial e contagem recíproca têm critérios próprios; não some períodos sem prova.
• Conversão especial posterior à EC 103 é vedada no RGPS; fator de conversão não é universal.
• Compare regras e renda com cálculo verificável; CNIS/simulador não dispensam saneamento de indicadores.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 3 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
