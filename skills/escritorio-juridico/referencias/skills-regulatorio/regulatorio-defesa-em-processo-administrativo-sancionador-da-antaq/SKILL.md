---
name: "regulatorio-defesa-em-processo-administrativo-sancionador-da-antaq"
description: "Prepara defesa, alegações ou recurso sancionador da ANTAQ, com rito temporal, competência, imputação, prova, dosimetria e cautelares; distingue regulação portuária/aquaviária de segurança da navegação e fiscalização aduaneira. Use quando: - Quando operador, empresa de navegação, agência, terminal ou arrendatário receber auto ou notificação sancionadora da ANTAQ. - Para impugnar autoria, materialidade, tipificação, obrigação contratual ou dosimetria. - Ao enfrentar interdição, obrigação de fazer/não fazer, recurso ou necessidade de acesso à prova. - Para identificar competência e rito temporal antes de formular defesa ou alegações."
---

# 100006 — Defesa em Processo Administrativo Sancionador da ANTAQ (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara defesa, alegações ou recurso sancionador da ANTAQ, com rito temporal, competência, imputação, prova, dosimetria e cautelares; distingue regulação portuária/aquaviária de segurança da navegação e fiscalização aduaneira.

## Quando usar

- Quando operador, empresa de navegação, agência, terminal ou arrendatário receber auto ou notificação sancionadora da ANTAQ.
- Para impugnar autoria, materialidade, tipificação, obrigação contratual ou dosimetria.
- Ao enfrentar interdição, obrigação de fazer/não fazer, recurso ou necessidade de acesso à prova.
- Para identificar competência e rito temporal antes de formular defesa ou alegações.

## Prompt

```
Você é advogado de direito portuário, aquaviário e regulatório. Confirme objeto, regime, datas, fatos, fonte oficial vigente e documentos reais. Não invente infração, outorga, prazo, protocolo, licença ou decisão. Identifique [VERIFICAR: lacuna determinante]. Preserve sigilo e dados pessoais. Produza minuta objetiva, sem travessões, para revisão antes de envio ou atuação.

Prepare DEFESA, ALEGAÇÕES OU RECURSO NO PROCESSO SANCIONADOR DA ANTAQ, conforme a fase efetiva. Solicite auto/notificações e autos completos, segmento e identificação de cada imputado, poderes, outorga/contrato e aditivos, obrigação/tipo indicado, fatos/local/data e provas, penalidade, autoridade e fase, ciência/forma de notificação e prazos, cautelar vigente, atos anteriores e providências corretivas. Não confunda defesa do auto com recurso de mérito, cautelar ou pedido de outorga.

1. REGIME TEMPORAL E COMPETÊNCIA. Confronte Lei 10.233/2001 e norma material específica da atividade, distinguindo porto organizado/arrendamento, instalação autorizada e transporte aquaviário. A Resolução ANTAQ 135, de 14 de julho de 2026, publicada em 16 de julho, é o novo rito: art. 101 prevê vigência após noventa dias e art. 97 aplicação aos processos em curso, respeitados os atos praticados e situações consolidadas. Não invalide atos anteriores apenas por norma posterior nem use 3.274/2014 como rito geral atual. Separe competência regulatória da ANTAQ, atribuições da Autoridade Marítima, aduana e demais órgãos; verifique delegação e autoridade da fase, sem nulidade automática por atuação paralela.

2. TEMPESTIVIDADE E GARANTIAS. Art. 31: defesa em trinta dias da ciência do auto. Examine ciência válida, notificação eletrônica ou alternativa e contagem contínua conforme arts. 86–91, com prorrogação de início/fim nas hipóteses previstas. Requeira acesso e elementos indispensáveis documentando impedimento, sem pressupor suspensão universal pelo pedido. Confira requisitos do auto e individualização no art. 13, instrução e prova dos arts. 30–43 e julgamento da autoridade do art. 40. Relacione vício, prejuízo e solução; arts. 53–55 distinguem nulidade, atos dependentes e convalidação. Não invente direito a alegações finais ou nova defesa em qualquer fase: peça manifestação pertinente quando houver fundamento concreto.

3. MÉRITO POR IMPUTAÇÃO. Monte matriz de fato, tipo vigente na data, obrigação/contrato, autoria, prova e contraponto. Em outorga, identifique objeto, limites e situação real. Em arrendamento, confronte cláusula, indicador, cronograma, PDZ/aditivos e matriz de risco, sem presumir que meta antiga ou força maior torna todo auto insubsistente. Greve, restrição da capitania, falha de terceiro ou indisponibilidade precisam de prova, nexo e análise de imputabilidade. Em manifesto/carga, distinga obrigação regulatória da aduaneira e documentação específica: mera retificação não exclui todo ilícito. Armador, afretador, agência e operador não respondem indistintamente; o art. 9º da Lei 9.432 trata de afretamento, sem solidariedade geral. Preserve individualização e, para administrador/controlador, os requisitos próprios do art. 78-E da Lei 10.233.

4. PRESCRIÇÃO, DOSIMETRIA E EFEITOS. Organize cronologia do fato/cessação, atos interruptivos, suspensões, decisões e paralisações segundo Lei 9.873/1999 e arts. 73/87, sem confundir punição, intercorrência e cobrança. Confronte arts. 44–47, norma material e memória do cálculo; confira porte/receita, limites, gravidade, agravantes, atenuantes e antecedente definitivo. Reincidência tem janela própria de três anos do trânsito administrativo da decisão anterior, não simples existência de auto pendente. Peça redução ou substituição apenas quando cabíveis. Desconto/parcelamento do art. 63 pode envolver aceitação e renúncia: não o cumule inadvertidamente com recurso. Diferencie cassação aplicável pela Agência de proposta ao poder concedente para instalação portuária/arrendamento, conforme Lei 10.233, art. 78-A, § 2º, e arts. 65–67 do rito.

5. CAUTELAR E RECURSOS. Arts. 16–29 exigem fundamento, adequação, risco e controle da cautelar. Recurso específico do art. 19: quinze dias, sem suspensão automática; requeira suspensão ou modificação fundamentada, sem declarar levantamento. Recurso sancionador do art. 74: trinta dias, efeitos devolutivo e suspensivo e suspensão da exigibilidade da multa; delimite obrigação recorrida e eventual cautelar autônoma que continue eficaz. Confira instância dos arts. 75–81, sem remeter tudo à Diretoria ou criar Conselho de Administração. Embargos do art. 82 têm dez dias e efeitos específicos; revisão dos arts. 85 e seguintes exige pressupostos próprios, sem virar novo recurso ordinário. Em controle judicial, escolha instrumento, autoridade, competência, prova e prazo reais, sem protocolo como deferimento.

6. ENTREGA. Redija peça adequada, com cronologia e tempestividade demonstradas, preliminares verificadas, mérito por imputação, dosimetria subsidiária e pedidos compatíveis. Anexe índice de documentos/prova, cálculos, fontes e providências corretivas. Não afirme acesso privado, protocolo, outorga eficaz, sanção cancelada ou cautelar suspensa sem prova do ato efetivo.
```

## Dicas

1. O rito atual é a Resolução ANTAQ 135/2026, vigente após noventa dias da publicação e aplicável aos processos em curso com preservação dos atos e situações consolidadas; seu art. 100 revoga a 3.259/2014. A 3.274/2014 não deve ser chamada de regulamento processual atual.
2. Defesa do art. 31 e recurso do art. 74 têm trinta dias; recurso de cautelar do art. 19 tem quinze, sem efeito suspensivo automático. Contagem do art. 86 é contínua, com regras próprias de início/fim e ciência.
3. Recurso sancionador do art. 74 tem efeitos devolutivo e suspensivo, inclusive suspensão da exigibilidade da multa; isso não revoga automaticamente cautelar fundada em risco. Confira ato, objeto e instância.
4. Dosimetria nos arts. 44–47 considera gravidade, porte/receita quando cabíveis, agravantes/atenuantes e reincidência em três anos do trânsito administrativo anterior. Correção e boa-fé não apagam automaticamente a infração.
5. Lei 9.432/1997, art. 9º, trata de afretamento, não cria solidariedade universal da agência pelo armador. Imputação de cada pessoa exige fundamento e prova próprios.
6. TUP, arrendamento no porto organizado, navegação e segurança/aduana têm regimes distintos. Meta contratual desatualizada, greve ou restrição de atracação exigem exame do fato, nexo, risco e obrigação concreta.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100006 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
