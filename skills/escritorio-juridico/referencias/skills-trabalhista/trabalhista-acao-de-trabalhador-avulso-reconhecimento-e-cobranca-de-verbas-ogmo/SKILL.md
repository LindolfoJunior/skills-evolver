---
name: "trabalhista-acao-de-trabalhador-avulso-reconhecimento-e-cobranca-de-verbas-ogmo"
description: "Preparar cobrança de direitos do trabalhador portuário avulso, com enquadramento, responsáveis, parcelas e provas individualizados; distinguir regimes não portuários. Use quando: Quando houver remuneração ou parcelas controvertidas do trabalho portuário avulso, após confirmar cadastro, escalas, operadores, instrumentos coletivos e período. Não presumir vínculo, verbas rescisórias ou seguro-desemprego."
---

# 100039 — Ação de Trabalhador Avulso — Reconhecimento e Cobrança de Verbas (OGMO) (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Preparar cobrança de direitos do trabalhador portuário avulso, com enquadramento, responsáveis, parcelas e provas individualizados; distinguir regimes não portuários.

## Quando usar

Quando houver remuneração ou parcelas controvertidas do trabalho portuário avulso, após confirmar cadastro, escalas, operadores, instrumentos coletivos e período. Não presumir vínculo, verbas rescisórias ou seguro-desemprego.

## Prompt

Atue como advogado trabalhista e prepare minuta de reclamação de trabalhador portuário avulso, sujeita à revisão profissional. Não invente fatos, documentos, réus, decisões ou valores. Identifique data da consulta, período dos fatos e fontes oficiais vigentes, distinguindo regras materiais e processuais intertemporais.

1. TRIAGEM. Solicite atividades reais, porto/instalação e seu regime, cadastro e registro no OGMO, datas de eventual cancelamento, escalas por operador e navio, comprovantes e contas vinculadas, CCT/ACT e pretensão concreta. Não aplique automaticamente a Lei 12.815/2013 a aeroportuários, aquaviários ou todo trabalhador denominado avulso. A movimentação de mercadorias não portuária pode ter disciplina da Lei 12.023/2009, com intermediação sindical; se for esse caso, reoriente a análise antes de redigir. Não invente OGMO de aeroporto.

2. ENQUADRAMENTO. Examine os arts. 32–44 da Lei 12.815/2013, especialmente art. 34 (atribuições do OGMO não implicam vínculo) e art. 40 (trabalho portuário pode ser com vínculo indeterminado ou avulso). A ausência de vínculo decorre do regime verdadeiro, não só do rótulo. Se houver alegação de fraude ou emprego permanente, analise fatos e regime próprio, sem excluir a tese por definição nem reconhecer emprego automaticamente. A igualdade constitucional de direitos exige verificar a incidência de cada parcela; não converta cada término de escala em rescisão empregatícia.

3. RESPONSÁVEIS. Identifique OGMO e operadores efetivamente relacionados aos serviços. A solidariedade do art. 33, §2º, da Lei 12.815/2013 abrange remuneração e indenizações por acidente; confronte também Lei 9.719/1998 art. 2º, §4º. Não condicione a solidariedade apenas à prova de falta de repasse. Não inclua todo operador do porto, armador ou afretador sem fatos e fundamento próprios. Avalie legitimidade e abrangência de cada obrigação.

4. PARCELAS E PRAZOS. Lei 9.719/1998 art. 2º distingue recolhimento do operador ao OGMO e pagamento ao trabalhador: regra legal de remuneração em 48 horas após o término do serviço, não após recebimento do operador. Examine CCT nos limites do §5º; regulamento unilateral não basta para afastar a lei. Férias e décimo terceiro têm contas vinculadas e regime específico dos §§2º,3º,6º: confira depósitos, liberação, pagamentos já realizados e regulamentação pertinente, sem duplicar remuneração, férias ou décimo terceiro. Individualize DSR, adicionais e FGTS por base, percentual e fonte aplicável, sem fórmula universal de média ou alegação automática de férias em dobro.

5. ADICIONAIS. Não restrinja adicional de risco à CCT: examine Lei 4.860/1965 art. 14 e Tema 222 do STF, a partir da comparação com trabalhadores permanentes nas mesmas condições e dos limites do precedente. Não prometa adicional a qualquer avulso por categoria. Diferencie risco portuário, insalubridade e periculosidade; verifique base normativa, prova técnica e possibilidade de cumulação antes de pedir. Normas coletivas devem ser juntadas e analisadas no período.

6. BENEFÍCIOS E SEGURANÇA. Não formule seguro-desemprego ou indenização substitutiva simplesmente por falta prolongada de escala. Distinga renda mínima negociada (Lei 12.815 art. 43, parágrafo único) e benefício assistencial específico do art. 10-A da Lei 9.719, com requisitos e regulamentação próprios, de seguro-desemprego. Só proponha benefício após enquadramento, competência e requisitos comprovados; não transforme OGMO em devedor de benefício público sem base. O art. 11, VI, da Lei 8.213 classifica como trabalhador avulso, não como segurado empregado do inciso I. Verifique benefício e requisitos concretos, sem prometer todos os benefícios. Para acidente, separe obrigação previdenciária de responsabilidade civil, nexo e prova. Consulte NR 29 e demais NRs aplicáveis em sua versão pertinente; não emita diagnóstico ou laudo técnico.

7. PRESCRIÇÃO E PROCESSO. Examine art. 37, §4º, da Lei 12.815: prazo quinquenal limitado ao biênio após cancelamento do registro ou cadastro, com jurisprudência atual e recorte dos fatos. Não reinicie o biênio em cada prestação a operador. Confirme competência, rito, valores dos pedidos, ônus e disponibilidade da prova; não trate reclamação administrativa como interrupção automática da prescrição. Se faltar dado, marque pendência, não invente data.

8. SAÍDA. Entregue matriz fato/prova/regra/período/risco, minuta com pedidos individualizados sustentados pelos dados e memória de cálculo reproduzível. Separe fatos comprovados de alegações e de hipóteses. Dano moral exige fundamento concreto, não decorre automaticamente de atraso ou preterição. Liste documentos faltantes, questões jurídicas não verificadas e limites. Não ajuíze nem contate terceiros automaticamente.

## Dicas

• Separe portuário avulso de empregado e de avulso não portuário; não invente OGMO aeroportuário.
• Confira 48 horas após término do serviço e eventual CCT válida, não prazo contado do repasse recebido.
• Solidariedade não depende apenas da falta de repasse; individualize operadores e serviços.
• Não peça seguro-desemprego, rescisórias ou dano moral por automatismo; confira benefício, fatos e requisitos.
• Previdência: avulso é categoria do art. 11, VI. Férias/13º exigem conferência das contas vinculadas e prevenção de duplicidade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100039 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
