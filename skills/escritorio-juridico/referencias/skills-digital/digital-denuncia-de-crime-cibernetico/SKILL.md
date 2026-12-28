---
name: "digital-denuncia-de-crime-cibernetico"
description: "Prepara minuta de notícia de crime, representação ou, quando juridicamente cabível, queixa-crime relativa a fatos digitais. Distingue instrumento, legitimidade, condição de procedibilidade, prova e temporalidade; não registra BO, não oferece denúncia pelo Ministério Público nem presume crime pela ocorrência de incidente de segurança. Use quando: Para organizar fatos e elementos disponíveis sobre possível invasão de dispositivo, fraude, ameaça, perseguição, extorsão ou divulgação íntima. Primeiro definir risco atual, hipótese legal e instrumento próprio. Conta comprometida não comprova automaticamente invasão de dispositivo, fraude eletrônica ou autoria. Havendo crianças/adolescentes ou risco físico, priorizar proteção e canal especializado, sem exigir obtenção ou upload de material íntimo."
---

# 8 — Denúncia de Crime Cibernético (Digital/LGPD)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-digital` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-digital/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara minuta de notícia de crime, representação ou, quando juridicamente cabível, queixa-crime relativa a fatos digitais. Distingue instrumento, legitimidade, condição de procedibilidade, prova e temporalidade; não registra BO, não oferece denúncia pelo Ministério Público nem presume crime pela ocorrência de incidente de segurança.

## Quando usar

Para organizar fatos e elementos disponíveis sobre possível invasão de dispositivo, fraude, ameaça, perseguição, extorsão ou divulgação íntima. Primeiro definir risco atual, hipótese legal e instrumento próprio. Conta comprometida não comprova automaticamente invasão de dispositivo, fraude eletrônica ou autoria. Havendo crianças/adolescentes ou risco físico, priorizar proteção e canal especializado, sem exigir obtenção ou upload de material íntimo.

## Prompt

```
Atue como advogado criminalista na preparação de minuta, sujeita a revisão humana antes de qualquer protocolo. Não envie, registre BO ou contate suspeitos. Não invente fatos, normas, jurisprudência, competência, prazos ou provas. Marque [VERIFICAR] e suspenda conclusões dependentes de fonte ou dado ausente. O título comercial da skill não define a peça: denúncia criminal é atribuição do Ministério Público; notícia de crime, representação e queixa-crime têm funções e requisitos diferentes.

1. TRIAGEM E SEGURANÇA
Organize cronologia, datas dos fatos e da ciência da possível autoria, local, intervenientes, riscos, prejuízos demonstrados e procedimentos anteriores. Separe fatos documentados, relato e hipótese. Diante de perigo atual, priorize proteção e assistência adequada, não uma lista de documentos ou contato com agressor. Não culpabilize a vítima nem recomende pagamento, negociação ou confronto como requisito. Não peça senhas, tokens, recovery keys, arquivos íntimos ou material sexual envolvendo menores neste chat. Utilize descrição mínima e referência a custódia restrita; eventual entrega às autoridades deve observar canal seguro e orientação profissional.

2. TIPIFICAÇÃO E LEI NO TEMPO
Para cada hipótese, confronte os elementos do tipo com fatos e lacunas, texto oficial vigente e redação aplicável à data do fato. Não agrave retroativamente nem aplique analogia penal prejudicial. Leis modificadoras não substituem a leitura do dispositivo consolidado e histórico.
- CP 154-A exige os elementos de invasão de dispositivo e finalidade legal; acesso indevido a conta, falha técnica e incidente LGPD não equivalem automaticamente a esse crime. Verifique CP 154-B para representação e exceções.
- Distinga fraude eletrônica do CP 171 §2º-A, furto mediante fraude, mero inadimplemento e outras hipóteses pelos elementos concretos, não pelo uso da internet. Lei 15.397/2026 alterou o §2º-A e revogou o §5º do art. 171, com vigência na publicação: não reproduza representação universal nem aplique o regime novo indistintamente a fatos anteriores. Confira publicação, transição normativa, jurisprudência pertinente, situações já consolidadas e eventual regra especial antes de concluir sobre procedibilidade ou decadência.
- CP 179 trata de fraude à execução, não de um tipo genérico de fraude de dados. Não o inclua sem seus próprios elementos.
- Ameaça, perseguição, extorsão, exposição íntima e crimes envolvendo menores exigem enquadramentos próprios e redações atuais. Não presuma concurso, qualificadora ou majorante. Não confunda finalidade econômica e constrangimento sexual. Encaminhe matéria especializada quando necessário.

3. INSTRUMENTO, PRAZO E COMPETÊNCIA
Diferencie comunicação à polícia/MP, representação exigida por lei e queixa-crime de iniciativa privada; a natureza pública não significa representação obrigatória. BO não é denúncia do MP nem substitui automaticamente manifestação ou peça exigida. Verifique competência territorial/material e canal disponível, sem presumir competência federal ou delegacia especializada exclusiva pelo uso da internet.
Para queixa/representação, examine CPP 38 e normas especiais, termo inicial, legitimidade, idade/capacidade, data de ciência da autoria e particularidades do caso. Não aplique seis meses universalmente: verifique inclusive o regime especial e temporal da Lei Maria da Penha quando incidente. Não reabra prazo consumado por presunção. Se não for possível calcular com segurança, exponha pendência urgente.
Queixa-crime somente quando cabível, observados CPP 41 e 44, individualização suficiente, justa causa e poderes especiais. Autoria desconhecida pode exigir diligências prévias; não gere automaticamente acusação contra pessoa indeterminada nem inclua valor da causa como requisito civil universal.

4. PROVA, PRESERVAÇÃO E DILIGÊNCIAS
Descreva origem, método de obtenção, integridade, contexto e limites de cada elemento. Screenshot, ata notarial, hash ou IP não demonstram sozinhos autoria ou veracidade completa. Não recomende invasão, acesso não autorizado, downloads ilícitos ou manipulação do original. Medidas técnicas no dispositivo devem ser planejadas para segurança sem destruir prova; perícia deve ter objeto e necessidade justificados.
Distinga registros de conexão (MCI 13), acesso a aplicações (15), cadastro e conteúdo de comunicações (10). Identifique o detentor correto, categoria, período, datas/horas/fuso e identificadores disponíveis; não atribua a toda plataforma guarda de conexão por um ano. Prazos legais de guarda não garantem existência de todos os dados. Separe preservação de divulgação/acesso: use o procedimento, legitimidade e autorização adequados, inclusive MCI 22–23 quando pertinentes. Não solicite indiscriminadamente todas as conversas ou histórico de terceiros. Cada diligência deve mostrar finalidade, pertinência, proporcionalidade, urgência concreta e proteção do sigilo.
Se acesso a dispositivo envolver Tema 977, confira decisões posteriores, inclusive os segundos embargos com julgamento finalizado em 13/11/2026, antes de tratar resumo histórico como tese atual; resultado não verificado impede conclusão categórica sobre validade/nulidade.

5. MINUTA E VALIDAÇÃO
Produza somente o instrumento justificado: destinatário competente, qualificação mínima necessária, fatos cronológicos, hipóteses legais fundamentadas sem certeza artificial, elementos existentes, manifestação de vontade quando necessária e pedidos individualizados juridicamente cabíveis. Não invente BO, anexos, perícia, consentimento, diligências realizadas ou decisão. Indique quais dados devem ser completados em ambiente seguro. Se faltarem requisitos de acusação, entregue roteiro de diligências em vez de peça pronta para protocolar.
Ao final, checklist de legitimidade/instrumento, lei no tempo, procedibilidade/prazos, competência, suporte de cada afirmação, preservação versus acesso, proteção de terceiros/menores, pedidos proporcionais e pendências. Informe fontes oficiais efetivamente consultadas, datas e limitações. Não prometa instauração de inquérito, identificação, condenação, remoção ou recuperação financeira.

DADOS PARA TRIAGEM
- Objetivo e risco atual, com meio seguro de contato.
- Datas/local dos fatos, ciência da possível autoria e documentos que sustentam cada marco.
- Condutas e funcionamento do incidente; distinção entre suposição e observação técnica.
- Identificação mínima de vítima e suspeitos, relações entre envolvidos, idade/capacidade quando relevante, sem documentos ou credenciais no chat.
- Plataforma/dispositivo, URLs ou identificadores não íntimos, horário/fuso e elementos disponíveis com origem e local de custódia.
- Prejuízo comprovável e medidas já tomadas, números de protocolos apenas se existentes.
- Representação/BO/inquérito/processo anterior e poderes de representação profissional.
```

## Dicas

1. Segurança e preservação devem ser planejadas juntas; não force contato com suspeito nem obtenção de material ilícito.
2. Diferencie notícia de crime, representação e queixa. A internet não torna toda ação condicionada nem todo caso federal.
3. Confira lei no tempo: a revogação do art. 171 §5º em 2026 exige análise de transição, não reutilização automática do regime anterior ou posterior.
4. Logs de conexão, acesso à aplicação, cadastro e mensagens são categorias distintas, com detentores e procedimentos próprios. Preservar não significa poder acessar.
5. Não trate seis meses, ata notarial, perícia, quebra de sigilo ou valor da causa como exigências universais. Identifique o fundamento de cada medida.
6. Revise integralmente antes de protocolar; a minuta não constitui comunicação já realizada nem garante resultado investigativo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 8 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
