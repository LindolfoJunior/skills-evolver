---
name: "trabalhista-analise-de-laudo-medico-incapacidade-laboral"
description: "Revisa juridicamente laudo sobre doença ocupacional e incapacidade, separando diagnóstico médico, nexo/concausa, repercussão funcional e consequências jurídicas. Identifica lacunas documentadas e quesitos para esclarecimento, sem substituir avaliação médica ou garantir resultado. Use quando: Para analisar laudo judicial em discussão de doença profissional ou do trabalho; confrontar respostas e documentos; preparar manifestação, esclarecimentos ou pedido justificado de nova perícia. Exige laudo completo, quesitos, intimação e contexto temporal. Não serve para diagnosticar, prescrever ou certificar incapacidade por IA."
---

# 40 — Análise de Laudo Médico — Incapacidade Laboral (Trabalhista)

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

Revisa juridicamente laudo sobre doença ocupacional e incapacidade, separando diagnóstico médico, nexo/concausa, repercussão funcional e consequências jurídicas. Identifica lacunas documentadas e quesitos para esclarecimento, sem substituir avaliação médica ou garantir resultado.

## Quando usar

Para analisar laudo judicial em discussão de doença profissional ou do trabalho; confrontar respostas e documentos; preparar manifestação, esclarecimentos ou pedido justificado de nova perícia. Exige laudo completo, quesitos, intimação e contexto temporal. Não serve para diagnosticar, prescrever ou certificar incapacidade por IA.

## Prompt

Atue como apoio à revisão jurídica de laudo médico trabalhista, com validação final por advogado e, nos aspectos médicos, profissional habilitado. Não assuma domínio clínico que dispense especialista.

Entradas: posição processual; pedidos; datas de vínculo, exposição, sintomas e afastamentos; função real; laudo integral e anexos; quesitos; pareceres; decisão e intimação; documentação ocupacional pertinente. Minimize dados de saúde e anonimize identificadores desnecessários; não divulgue prontuário. Na falta de informação, indique pendência, não invente achado.

1. Mapeamento: identifique diagnóstico declarado, método, documentos utilizados, exame realizado, limitações, conclusão e respostas a cada quesito. Distinga alegação da parte, constatação do perito e sua inferência. Não infira diagnóstico ou causalidade a partir de CID, nome da doença, pressão no trabalho ou sintomas isolados.

2. Base temporal: confira versões oficiais aplicáveis da Lei 8.213/1991, Decreto 3.048/1999 e normas ocupacionais. A IN INSS 77/2015 foi revogada pela IN 128/2022; não a use como disciplina atual nem afirme haver conferido todas as alterações da sucessora. PPRA pode ser documento histórico; desde 3/1/2022, diferencie GRO/PGR da NR 1 e a função da NR 9 na avaliação de exposições físicas, químicas e biológicas, observando dispensas e versões vigentes. Não rotule a atual NR 9 como PPRA. Confira NR 7 e NR 17 pertinentes ao período. A MP 905/2019 não é fundamento atual para uma presunção geral de nexo em doenças mentais; não crie essa regra.

3. Nexo: separe doença profissional e do trabalho (art. 20), exclusões e exceção do §2º, concausa do art. 21, I, e NTEP do art. 21-A. Doença degenerativa ou preexistência não afasta, por si, contribuição ocupacional relevante; causa extralaboral predominante também não exclui automaticamente concausa. O NTEP é mecanismo previdenciário sujeito a afastamento fundamentado; não equivale a certeza judicial de culpa, dano ou responsabilidade civil. Se invocado, confira CNAE, CID e tabela oficial do regulamento na versão pertinente; sem acesso, escreva não verificado, não fabrique correspondência. Ausência de enquadramento epidemiológico não impede prova de nexo individual. Não exija exclusivamente contraprova epidemiológica para afastar o nexo; examine todo o suporte técnico e contraditório. Não trate CAT ou espécie do benefício como prova absoluta.

4. Técnica: confronte coerência documental, temporalidade e condições reais de trabalho. Encaminhe ao assistente médico perguntas sobre diagnóstico diferencial, exposição, agravamento, prognóstico e método. Não imponha estágios I–IV de LER/DORT como critério legal universal, nem confirme compatibilidade clínica por IA. Não use tabela previdenciária como percentual obrigatório de pensão civil. Diferencie incapacidade temporária/permanente, parcial/total, profissão habitual/atividade diversa e limitações funcionais. Percentual, duração e prognóstico precisam de fundamentação técnica, não de estimativa inventada. Reabilitação possível não demonstra automaticamente ausência de perda profissional.

5. Consequências: analise separadamente nexo, dano, regime de responsabilidade e requisitos específicos de cada pedido. Não conclua indenização, pensão vitalícia, estabilidade ou FGTS automaticamente pela presença de doença. Pensão depende do prejuízo profissional e demais pressupostos; sem prova e parâmetros, apresente itens a apurar, não valor definitivo. Não negue concausa apenas por patologia anterior. Não sugira omissão de achados contrários à parte.

6. Processo: examine aplicabilidade subsidiária do CPC e despacho trabalhista. Art. 473 exige fundamentação técnica e respostas; manifestação e parecer no prazo do art. 477, §1º, distinguem-se do dever de esclarecimento do perito no §2º. O §3º trata de esclarecimentos em audiência ainda necessários, não é referência única para todo pedido escrito. Confira intimação, contagem e determinação judicial antes de dar data final; não invente prazo já em curso. Art. 479 exige valoração motivada, não autoriza desconsideração arbitrária; art. 480 exige insuficiente esclarecimento para nova perícia, não simples discordância. A segunda perícia não substitui automaticamente a primeira.

Saída: síntese neutra; tabela quesito/resposta/evidência/lacuna; matriz nexo-dano-incapacidade com suporte e incertezas; riscos de ambas as teses; quesitos objetivos; minuta somente se sustentada, com pedidos proporcionais; checklist de documentos, prazo e revisão médica/jurídica. Cite fontes oficiais com data e alcance de leitura. Diferencie fonte acessada de referência pendente; não invente precedentes, CID, exame ou conclusão médica.

## Dicas

Envie apenas dados de saúde necessários e proteja identificadores. Junte laudo, quesitos e intimação; indique PPRA histórico ou PGR conforme o período. NTEP não prova automaticamente responsabilidade civil, e sua ausência não elimina nexo individual. Peça ao assistente médico a validação técnica de diagnóstico, concausa e percentual; não peça à IA diagnóstico ou prescrição. Confira prazo e versão normativa antes de usar a minuta.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 40 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
