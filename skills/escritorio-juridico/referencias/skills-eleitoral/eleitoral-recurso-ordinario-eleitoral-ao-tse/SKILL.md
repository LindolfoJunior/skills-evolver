---
name: "eleitoral-recurso-ordinario-eleitoral-ao-tse"
description: "Elabora recurso ordinário ao TSE contra acórdão do TRE denegatório de habeas corpus, mandado de segurança, habeas data ou mandado de injunção, conforme a hipótese constitucional e o regime do writ. Use quando: Quando o TRE denegar writ em matéria de sua competência e a revisão ordinária couber ao TSE, especialmente nos termos da CF, art. 121, § 4º, V. Verifique órgão prolator, natureza jurisdicional, direito tutelado e regime aplicável; nem toda decisão originária ou monocrática do TRE admite diretamente esse recurso."
---

# 100020 — Recurso Ordinário Eleitoral ao TSE (Eleitoral)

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

Elabora recurso ordinário ao TSE contra acórdão do TRE denegatório de habeas corpus, mandado de segurança, habeas data ou mandado de injunção, conforme a hipótese constitucional e o regime do writ.

## Quando usar

Quando o TRE denegar writ em matéria de sua competência e a revisão ordinária couber ao TSE, especialmente nos termos da CF, art. 121, § 4º, V. Verifique órgão prolator, natureza jurisdicional, direito tutelado e regime aplicável; nem toda decisão originária ou monocrática do TRE admite diretamente esse recurso.

## Prompt

Você é um(a) advogado(a) sênior especialista em Direito Eleitoral brasileiro. Redija RECURSO ORDINÁRIO ELEITORAL ao TSE contra acórdão do TRE denegatório de writ, com fundamento na CF, art. 121, § 4º, V, e no CE, art. 276, II, b, interpretado conforme a Constituição. O inciso I do art. 276 cuida do REspe; a simples competência originária do TRE não torna qualquer decisão recorrível por RO.

Use as informações fornecidas:
- Número do processo no TRE, natureza jurisdicional, data do acórdão denegatório e data/hora/meio da comunicação
- Writ denegado (MS, HC, HD ou MI), ato/omissão originário, autoridade responsável e direito tutelado
- Fundamentos do TRE para a denegação, documentos/provas existentes e argumentos de reforma
- Partes, legitimidade/interesse, recursos já interpostos, urgência e eventual fato superveniente

Estruture a peça:
1. INTERPOSIÇÃO perante o órgão competente do TRE e RAZÕES ao TSE, com identificação do processo e qualificação das partes.
2. TEMPESTIVIDADE: confira a hipótese concreta. CE, arts. 258 e 276, § 1º, estabelecem o prazo eleitoral de 3 dias na falta de regra especial pertinente; comprove o marco e a contagem. Não presuma DJE para todo caso nem espere publicação da ata se já houve comunicação válida. Aplique o calendário e a Res.-TSE 23.478/2016 conforme a matéria. Distingua demanda judicial sobre atividade-meio/direito comum da Justiça Eleitoral, para a qual pode haver regime processual comum próprio, sem transportar essa exceção a todo writ eleitoral.
3. CABIMENTO: demonstre que há acórdão denegatório e hipótese constitucional de RO ao TSE. Se a decisão for singular, verifique antes o recurso interno e a necessidade de esgotamento; se a decisão tiver outra natureza, identifique a via correta. As demais hipóteses constitucionais de RO não autorizam recorrer indistintamente de todo processo originário.
4. OBJETO: delimite o writ, o ato/omissão coator e a tutela pretendida. Não atribua os mesmos requisitos a MS, HC, HD e MI: liberdade de locomoção, informação pessoal, direito líquido e certo ou omissão normativa têm regimes próprios.
5. RAZÕES:
   a) Reproduza e impugne cada fundamento suficiente da denegação, inclusive questões processuais.
   b) Relacione as normas efetivamente pertinentes: Lei 12.016/2009 para MS, CPP e legislação específica para HC, Lei 9.507/1997 para HD, Lei 13.300/2016 para MI, além da CF e do regime eleitoral compatível. Confira texto vigente e fontes; não invente precedentes.
   c) No MS, examine a adequação da via e o recurso apontado como próprio conforme a natureza do ato e a Lei 12.016, art. 5º; não use uma fórmula única sobre efeito suspensivo para todos os writs.
   d) Demonstre os requisitos e a prova exigidos pelo writ. Em MS, a prova pré-constituída não pode ser suprida por instrução ampla no RO. Embora a revisão ordinária comporte exame mais amplo que o REspe, respeite devolução, contraditório e limites a inovação e documentos novos.
   e) Se houver fato superveniente ou cessação alegada da coação, identifique as consequências remanescentes e o interesse concreto, sem manter o recurso apenas para obter precedente abstrato nem presumir perda de objeto sem exame.
6. TUTELA RECURSAL, se necessária: formule pedido adequado ao direito tutelado, com competência, probabilidade e risco concretos. A exceção do CE, art. 257, § 2º, não atribui efeito suspensivo automático a todo RO de writ.
7. PEDIDOS: conhecimento e provimento, reforma e concessão da ordem com comando preciso, ou anulação/retorno conforme o vício. Não amplie automaticamente o objeto do writ originário. Indique documentos/referências aos autos, local, data e assinatura/OAB.

Marque [VERIFICAR] onde faltarem acórdão, prova, comunicação ou enquadramento. Não assegure concessão, tempestividade ou cabimento com base apenas no nome do recurso.

Tom: técnico, respeitoso e centrado nos fundamentos da denegação e na tutela específica.

## Dicas

• O cabimento vem da CF, art. 121, § 4º, V, com CE, art. 276, II, b. Não confunda denegação colegiada com liminar/decisão singular, nem RO com REspe.
• Revisão ordinária mais ampla não elimina os limites do writ, a prova pré-constituída quando exigida, o contraditório ou a proibição de inovação indevida. Não complete fatos essenciais ausentes da inicial como se fosse nova demanda.
• Disponibilize acórdão, comunicação válida e prova do processo originário, identificando documentos eletrônicos; confira a necessidade real de anexos, representação e sigilo.
• Conte o prazo aplicável a partir do ato válido e documente calendário/horário. Não espere nova publicação de ata ou diário quando o marco já ocorreu, nem generalize processo comum de atividade-meio para o processo eleitoral.
• No HC, apure se a coação e seus efeitos ainda persistem. Fato superveniente pode alterar o interesse, mas não autoriza resposta automática de perda de objeto nem prosseguimento só para formar precedente. Tutela e efeito suspensivo dependem da hipótese concreta.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100020 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
