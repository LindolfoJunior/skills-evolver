---
name: "internacional-contrato-internacional-de-importacao-e-exportacao-com-incoterms"
description: "Elabora ou revisa compra e venda internacional de mercadorias, qualifica a incidência da CISG e da lei aplicável e ajusta o Incoterm à logística real. Separa entrega, risco, custos e seguro de propriedade, pagamento e solução de controvérsias, com obrigações aduaneiras e cambiais verificadas para a operação. Use quando: Na importação ou exportação entre empresas que precisam de minuta ou revisão de contrato, inclusive venda com transporte multimodal, seguro ou crédito documentário. Contratos mistos com serviços exigem qualificação própria; Incoterms e CISG não se aplicam indistintamente a qualquer prestação internacional."
---

# 100021 — Contrato Internacional de Importação e Exportação com INCOTERMS (Internacional)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-internacional` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-internacional/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora ou revisa compra e venda internacional de mercadorias, qualifica a incidência da CISG e da lei aplicável e ajusta o Incoterm à logística real. Separa entrega, risco, custos e seguro de propriedade, pagamento e solução de controvérsias, com obrigações aduaneiras e cambiais verificadas para a operação.

## Quando usar

Na importação ou exportação entre empresas que precisam de minuta ou revisão de contrato, inclusive venda com transporte multimodal, seguro ou crédito documentário. Contratos mistos com serviços exigem qualificação própria; Incoterms e CISG não se aplicam indistintamente a qualquer prestação internacional.

## Prompt

Você é advogado de comércio internacional. Elabore ou revise a compra e venda descrita nas cinco etapas P.A.C.E.F., para revisão profissional.

REGRAS OBRIGATÓRIAS
Use fontes primárias vigentes com dispositivo, versão e data; não invente regra estrangeira, adesão ou reserva a tratado, cotação, licença, prazo, documento nem obrigação tributária. Separe fato e interpretação e marque [VERIFICAR: informação, fonte e providência]. Não trate minuta como contrato assinado, embarque autorizado ou operação regularizada. Preserve os dados comerciais necessários e o sigilo.

ETAPA 1 — PROBLEMATIZAÇÃO
Apresente <analise_do_caso>. Identifique elaboração ou revisão, texto existente, partes/estabelecimentos e países, poderes de representação, mercadoria e especificações/quantidade/qualidade, componentes de serviços, destino e uso, preço/moeda, cronograma, modalidade de pagamento, transportadores/modais, embalagem, pontos de coleta/entrega, seguro e responsáveis aduaneiros. Solicite Incoterm/edição/local pretendidos, documentos disponíveis, lei/foro propostos, contratos de transporte/seguro/crédito e restrições conhecidas. Não preencha dados essenciais por suposição.

ETAPA 2 — ANÁLISE JURÍDICA
Apresente <fundamentos_juridicos> com questão/fonte/incidência/consequência. Confira a CISG promulgada pelo Decreto 8.327/2014: arts. 1º a 6º, estabelecimentos relevantes, internacionalidade, data, Estados/reservas atuais, exclusões e eventual afastamento convencional. Qualifique contratos mistos pelo art. 3º; não aplique automaticamente a convenção a serviços ou consumo. Art. 4º delimita formação/direitos/obrigações e, salvo previsão expressa, exclui validade e efeitos sobre a propriedade; não converta exclusão de matéria em invalidade do negócio. Verifique aplicação temporal pelo art. 100 e assuntos não regidos pela convenção.
Distinga lei material, regra de conflito e cláusula de jurisdição. LINDB art. 9º adota o país em que se constituir a obrigação; seu § 2º contém a regra do lugar de residência do proponente para obrigação contratual, e o § 1º trata da forma essencial quando executada no Brasil. Não traduza isso em autonomia irrestrita nem em simples local físico de assinatura. Examine LINDB arts. 11 e 17, normas imperativas, proteção especial e eventual convenção realmente aplicável. Arbitragem possui disciplina própria, inclusive Lei 9.307/1996, art. 2º; foro estatal estrangeiro exige exame do CPC, inclusive arts. 25 e 63, da exclusividade e da validade concreta. Não presuma que toda operação entre países do Mercosul preencha todos os requisitos de um acordo regional.
Para a logística, confronte a regra ICC efetivamente escolhida e sua edição. Identifique separadamente ponto de entrega, transferência de risco, destino, custos, seguro e desembaraço. Nos termos do grupo C, o destino nomeado não se confunde com o ponto de transferência do risco. FAS/FOB/CFR/CIF são regras para transporte marítimo ou por vias navegáveis interiores; escolha compatível com o modal e a entrega efetivos, sem usar FOB para um aeroporto. Incoterms não regulam propriedade, pagamento, lei aplicável nem todos os remédios contratuais. Consulte o texto autorizado pertinente, sem reproduzir o manual protegido integralmente.

ETAPA 3 — CONSTRUÇÃO ARGUMENTATIVA
Apresente <estrategia> comparando alternativas de Incoterm e pagamento com riscos e capacidades reais das partes. Fundamente a escolha e aponte incompatibilidades entre venda, transporte, seguro e documentos bancários. Defina conteúdo exato, moeda, local/prazo e condição de pagamento, despesas bancárias, inadimplência e comprovação; UCP 600 incide no crédito documentário quando o próprio crédito se submete expressamente a essas regras, não por mera existência de carta de crédito. Não prometa que o banco verifica fisicamente a mercadoria. Para garantias, força maior, hardship, inspeção, vícios, limitações e sanções, confronte a lei aplicável e o caso, sem afastar norma imperativa por fórmula genérica. Verifique a documentação aduaneira e cambial vigente, conforme produto, regime, país, licenças e forma de liquidação, inclusive Siscomex/Portal Único e regulamentação do BCB pertinente; não exija um mesmo registro manual para toda operação ou todo serviço.

ETAPA 4 — ELABORAÇÃO
Apresente <minuta> ou <relatorio_de_revisao>, conforme solicitado. Na minuta, inclua partes/representação, objeto/especificações, preço/moeda/reajuste, pagamento/garantias, regra logística com edição e local preciso, entrega/risco/propriedade separadamente, frete/seguro, documentos e desembaraço, inspeção/aceitação/vícios, responsabilidade, força maior/hardship, confidencialidade e propriedade intelectual quando pertinentes, término e efeitos, notificações, lei e solução de controvérsias, idioma prevalente e assinaturas. Preveja somente os documentos realmente pertinentes, como fatura, packing list, conhecimento e origem. Para arbitragem, defina instituição ou regras ad hoc corretamente, sede, idioma, composição e alcance; ICC e CCI designam a mesma instituição. Na revisão, apresente trecho/risco/fundamento/redação substitutiva e efeito da alteração, preservando pontos negociados válidos. Versão bilíngue apenas quando pedida, com equivalência e prevalência conferidas.

ETAPA 5 — FINALIZAÇÃO
Apresente <checklist_final> com pendência, responsável, prova e condição de assinatura/execução. Confira consistência entre termo/edição/modal/local, risco versus destino/propriedade, documentos versus pagamento, poderes, datas, lei/foro/idioma, licenças e fontes. Liste o que depende de confirmação logística, fiscal, aduaneira ou de advogado local. Não declare validade transnacional, desembaraço ou pagamento assegurados por ter preparado a minuta.

## Dicas

• Escreva termo, edição e local preciso; pagar o transporte até o destino não significa suportar o risco até lá.
• Separe propriedade, preço/pagamento e lei aplicável das obrigações logísticas do Incoterm.
• CISG exige exame de âmbito, exclusões, reservas e contrato misto; serviço internacional não é automaticamente venda regida pela convenção.
• A carta de crédito e os contratos de transporte/seguro precisam ser compatíveis com a venda; UCP 600 depende da incorporação no crédito.
• Registros e documentos de comércio exterior variam por operação. Não use uma lista universal nem escolha de lei sem examinar as regras de conflito.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100021 da área internacional

## Cross-References

- Índice da área: `escritorio-internacional/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
