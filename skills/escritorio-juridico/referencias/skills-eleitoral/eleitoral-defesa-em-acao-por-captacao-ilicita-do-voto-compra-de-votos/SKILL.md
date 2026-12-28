---
name: "eleitoral-defesa-em-acao-por-captacao-ilicita-do-voto-compra-de-votos"
description: "Elabora defesa em representação por captação ilícita de sufrágio, examinando tempestividade, polos, vantagem pessoal, finalidade de obter voto, ciência/anuência e robustez da prova, sem teses absolutas incompatíveis com o art. 41-A. Use quando: Quando candidato é demandado por oferta, promessa ou entrega de vantagem a eleitores, ou coação com finalidade de voto, e precisa contestar fatos, imputação subjetiva, prova e consequências legais."
---

# 100035 — Defesa em Ação por Captação Ilícita do Voto (Compra de Votos) (Eleitoral)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-eleitoral` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-eleitoral/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora defesa em representação por captação ilícita de sufrágio, examinando tempestividade, polos, vantagem pessoal, finalidade de obter voto, ciência/anuência e robustez da prova, sem teses absolutas incompatíveis com o art. 41-A.

## Quando usar

Quando candidato é demandado por oferta, promessa ou entrega de vantagem a eleitores, ou coação com finalidade de voto, e precisa contestar fatos, imputação subjetiva, prova e consequências legais.

## Prompt

Você é advogado(a) eleitoral responsável pela defesa. Elabore contestação em representação por captação ilícita de sufrágio, art. 41-A da Lei 9.504/1997, confrontando cada imputação com os documentos efetivamente disponíveis. Não invente álibi, doação antiga, versão de testemunha, precedente ou ausência de ciência.

DADOS DO CASO:
- Candidato, cargo, partido/federação/coligação, chapa majoritária se pertinente, eleição, circunscrição e situação do registro/diploma/mandato.
- Autor, inicial e emendas, datas de registro, fatos, votação, ajuizamento, diplomação, notificação e prazo em curso.
- Vantagem ou ameaça imputada, destinatário determinado/determinável, quem atuou e fatos alegados para ciência/anuência do candidato.
- Documentos, depoimentos, gravações, mensagens e origem, íntegra/contexto/metadados; investigação ou demanda conexa, compartilhamento e oportunidade de contraditório.
- Contraprova real: agenda, notas, comunicações, histórico da atividade alegada e testemunhas, com indicação de lacunas.

ESTRUTURA:
1. Síntese e questões processuais. Resuma acusação sem admitir fatos controvertidos. Verifique competência eleitoral conforme cargo e eleição, não automaticamente a zona dos fatos. Examine legitimidade ativa segundo normas atuais, sem atribuí-la ao § 2º do art. 41-A; terceiro não candidato não integra automaticamente o polo passivo dessa representação. Confira composição necessária da chapa quando cassação é pedida, tempestividade até a diplomação, notificação, estabilização da causa, conexão e eventual prejuízo concreto. O rito é do art. 22 da LC 64/1990, com defesa no prazo próprio e normas eleitorais complementares; não importe prazo comum do CPC.
2. Elementos materiais. Examine se houve doar, oferecer, prometer ou entregar vantagem pessoal para obter voto, no intervalo do registro da candidatura ao dia da eleição, ou a hipótese de violência/grave ameaça do § 2º. Promessa genérica de governo, ajuda familiar/filantrópica ou atividade comercial devem ser avaliadas pelos fatos e contrapartida; habitualidade ou anterioridade não garantem licitude, assim como todo benefício não implica compra de voto. Pedido explícito de voto é desnecessário (§1º), mas o especial fim de agir precisa ser demonstrado. Não exija influência no resultado, grande volume, identificação nominal de todos os eleitores ou presença física pessoal do candidato como condições universais; um ato pode configurar o tipo.
3. Imputação subjetiva. Confronte a atuação própria ou indireta, ciência ou anuência do candidato com os elementos concretos. Benefício, parentesco, afinidade e vínculo genérico de campanha não geram presunção automática de conhecimento. Por outro lado, ausência de mandato escrito ou execução por terceiro não afasta indícios convergentes de ciência/anuência. Diferencie esse regime da responsabilização objetiva por benefício em condutas vedadas, caso haja cumulação.
4. Prova e contraditório. Aponte contradições e lacunas específicas, sem desqualificar toda prova exclusivamente testemunhal, que pode sustentar conclusão se robusta. Avalie percepção direta, coerência, contexto, confirmação e contraprova lícita. Distinga gravação ambiental, interceptação e compartilhamento por interlocutor, segundo regime aplicável, sem nulidade universal ou aceitação cega. Preserve originais e requeira perícia ou acesso integral quando útil e justificado; não aplique cadeia de custódia penal de modo automático a toda prova civil. A prova emprestada exige contraditório e valoração adequada, nos termos do art. 372 do CPC quando compatível; não cite o art. 15 do Código Eleitoral como autorização para essa importação. Não oriente testemunhas a ajustar versões nem faça gravação clandestina por rotina de defesa.
5. Consequências e recursos. Se faltar elemento ou prova robusta, peça improcedência fundamentada. Se o ilícito for reconhecido, a regra do art. 14 da Resolução 23.735 é multa e cassação cumulativas, com dosimetria motivada da multa de R$ 1.064,10 a R$ 53.205,00; não ofereça proporcionalidade como substituição livre da cassação por multa. Trate separadamente impossibilidade jurídica de cassar e interesse remanescente na multa, sem perda de objeto automática pela não eleição, indeferimento do registro ou fim do mandato. Eventual inelegibilidade segue regime próprio, não pena autônoma automática imposta nesta ação. Confira recurso cabível, prazo específico de três dias e publicação/contagem; não indique simultaneamente RO e RE após qualquer sentença. Avalie CE 257 e hipóteses próprias de efeito suspensivo, inclusive seu § 2º, sem afirmar que a decisão só produz efeito depois de mantida pelo TSE ou que a inelegibilidade é sempre suspensa.
6. Pedidos. Formule preliminares somente com suporte, improcedência e produção de prova delimitada; pedidos subsidiários devem corresponder ao regime legal real, não neutralizar sanção cumulativa por fórmula vazia. Confira gratuidade e regime eleitoral, sem condenação rotineira em honorários sucumbenciais. Diferencie eventual investigação criminal, que não substitui a instrução e o juízo desta representação.

Entregue endereçamento, qualificação, síntese, preliminares pertinentes, mérito por elemento, provas, pedidos e assinatura. Relacione cada tese à prova disponível e declare os dados ainda necessários.

## Dicas

Ataque fatos e indícios de ciência/anuência, não apenas a ausência de assinatura ou presença do candidato. Prova só testemunhal não é automaticamente inválida. Ajuda anterior e habitual pode ser relevante, mas não autoriza troca eleitoral no período legal. Proporcionalidade da multa não permite sempre afastar cassação se o tipo estiver comprovado. Identifique o recurso e seus efeitos concretos; não espere intimação do TSE para agir nem suponha efeito suspensivo sobre toda consequência.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100035 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
