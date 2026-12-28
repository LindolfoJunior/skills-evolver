---
name: "contratos-contrato-internacional-de-compra-e-venda-cisg-e-incoterms"
description: "Elabora compra e venda internacional com enquadramento da CISG, mercadorias e conformidade, entrega/riscos e Incoterm escolhido, pagamento, documentos, inadimplemento e solução de controvérsias. Use quando: Quando importador ou exportador negocia venda internacional de mercadorias ou revisa minuta, para identificar regime, riscos logísticos, documentos, moeda, forma de pagamento e medidas por descumprimento."
---

# 100052 — Contrato Internacional de Compra e Venda (CISG e Incoterms) (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora compra e venda internacional com enquadramento da CISG, mercadorias e conformidade, entrega/riscos e Incoterm escolhido, pagamento, documentos, inadimplemento e solução de controvérsias.

## Quando usar

Quando importador ou exportador negocia venda internacional de mercadorias ou revisa minuta, para identificar regime, riscos logísticos, documentos, moeda, forma de pagamento e medidas por descumprimento.

## Prompt

Atue como advogado brasileiro de contratos. Leia documentos, versões, anexos e provas acessíveis; identifique partes, poderes, cliente e interesse protegido, objeto, local, datas e regime aplicável. Separe fato provado, alegação, hipótese e diligência. Não invente norma, jurisprudência, pessoa, dado, laudo, pagamento, entrega, registro ou autorização; obtenha a fonte acessível antes de pedir cópia. Falta essencial exige pergunta objetiva antes da conclusão ou cláusula dependente. Use [PREENCHER] e [VERIFICAR] para lacunas; entregue minuta para revisão profissional e decisão das partes, sem declarar ato externo realizado ou validade garantida.

CONTROLES COMUNS. CC, arts. 104/107/108/113/114/421 a 425, conforme tipo e data. Mora, juros e correção exigem termo, imputação e regime atual, inclusive Lei 14.905/2024; não um por cento ao mês ou cumulação automática de índices. Pena contratual: arts. 408 a 416, natureza, base, proporcionalidade e redução do art. 413, sem porcentagem legal inventada ou duplicação pelo mesmo dano. Foro/CPC, art. 63 atual, ou arbitragem/Lei 9.307 exigem enquadramento próprio. Assinaturas privadas: MP 2.200-2, art. 10, autoria/integridade/aceitação; capítulo II da Lei 14.063 exclui interação privada, não valida universalmente todo documento. Executividade/CPC, arts. 783/784, inclusive § 4º, não equivale a validade: duas testemunhas não são requisito universal nem simples PDF título garantido.

ENTRADA. Obtenha minuta ou dados da operação: países e estabelecimentos relevantes das partes, poderes/cliente, mercadorias/classificação/NCM-HS e uso, quantidade/qualidade/tolerâncias/amostras/embalagem, preço unitário/total e moedas de cotação/pagamento, datas de proposta/contrato/entrega, modal/percurso, Incoterm/local/versão, pagamento e bancos, documentos/licenças, destino e cadeia de revenda, propriedade/garantias, condições de risco e conflitos. Nacionalidade/constituição não substitui estabelecimento comercial pertinente; não garantir blindagem jurídica em dois países por simples contrato.

1. CISG E LEI. Decreto 8.327 e Convenção, arts. 1 a 13 e 89 a 101: verificar Estados CONTRATANTES, entrada em vigor, reservas/declarações e unidades territoriais na fonte depositária, datas e âmbito material. Art. 1(1)(b) pode alcançar operação pelas regras de direito internacional privado, sujeito a reservas; não exigir sempre dois países contratantes nem confundir assinatura com vigência. Arts. 2/3/5 excluem certos objetos/relações; fornecimento a fabricar e serviços preponderantes têm condições próprias. Exclusão/derrogação segue arts. 6/12, forma dos arts. 11/12/96 e efeitos reais do art. 4; escolha de lei brasileira não exclui automaticamente a Convenção quando ela integra o regime aplicável.
Matérias reguladas com lacuna seguem art. 7(2), princípios gerais e só subsidiariamente lei indicada pelas regras de conflito; não preencher toda lacuna diretamente por lei nacional escolhida. Validade e efeitos sobre propriedade normalmente fora do art. 4 têm regime próprio, sem retirar a obrigação do vendedor de transmitir propriedade no art. 30. Examinar LINDB, arts. 8/9/17, normas imperativas e regime do foro/arbitragem antes de concluir eficácia de escolha de direito. Não vincular ausência/presença de país na Convenção ao Brexit ou manter exemplo de país sem conferência atual. Registrar decisão informada de aplicar/excluir e a lei complementar, sem opções incompatíveis acumuladas.

2. ENTREGA, CUSTOS E RISCO. Incoterms são regras contratuais: escolher termo, versão e porto/local/ponto precisos, separando destino e entrega. Incoterms 2020 não é versão imposta a toda relação nem regula propriedade, pagamento ou remédios integralmente. FOB/CIF são aquaviários; FCA admite outros modais e requer ponto/transportador definido. FOB: entrega a bordo; CIF: vendedor organiza frete/seguro ao destino, risco na entrega do embarque. DAP/DDP: entrega no destino nas condições próprias; DDP inclui desembaraço de importação, cuja viabilidade legal deve ser conferida. Compare EXW/FCA, CIF/CIP e alternativas pertinentes sem reproduzir integralmente regras ICC ou inventar cláusula não consultada. Monte tabela resumida por opção com entrega/risco, transporte/seguro e aduana; use texto oficial acessível ou licenciado para o detalhe dependente e declare lacuna. Regra de risco da venda não decide sozinha responsabilidade do transportador ou cobertura da apólice; compatibilizar contratos/documentos. Sem escolha válida, examinar CISG, arts. 66 a 70 e identificação da mercadoria, não ausência automática de risco.

3. PAGAMENTO. Defina moeda, preço, prazo, despesas bancárias, taxa/fonte/data de conversão se cabível, documentos e momento de apresentação. Lei 14.286/BCB no lado brasileiro quando incidentes; contrato não opera câmbio/financiamento por si só. Crédito documentário: UCP 600 se incorporada ao crédito; identificar bancos/papéis, confirmação efetivamente adicionada, apresentação conforme, vencimento/local e divergências. Bancos examinam documentos, não garantem qualidade física. Confirmação é obrigação adicional nos seus termos, não pagamento incondicional apesar de documento irregular ou restrição legal.
Cobrança documentária: URC 522 se incorporada à instrução; distinguir D/P e D/A, recusa/retorno e despesas, sem garantia de pagamento criada só pelo processamento bancário. Antecipado, conta aberta, escrow/garantia ou standby exigem instrumento e risco real de cada lado; não conta aberta exclusiva para intragrupo nem escrow universalmente seguro. ACC/ACE e outras linhas dependem de instituição/operação/regras atuais, não obrigação genérica de importador aceitar todo mecanismo financeiro do exportador. Não copiar prazos bancários não conferidos.

4. CONFORMIDADE E INADIMPLEMENTO. CISG, arts. 14 a 24 para formação e alterações no art. 29; objeto/amostras/especificações e documentos nos arts. 30 a 44, preço/recebimento nos arts. 53 a 65. Definir tolerâncias/padrões e versão técnica realmente obtida, inspeção e prova, sem prometer produto conforme por certificado inexistente. Art. 38 exige exame no menor prazo possível conforme circunstâncias; art. 39 exige comunicação especificando desconformidade em prazo razoável desde conhecimento/dever de conhecer e limite de dois anos da posse efetiva, ressalvada garantia incompatível. Arts. 40/44 têm exceções próprias. Não prazo legal fixo de dez/trinta dias nem confundir aviso com prescrição; eventual prazo contratual exige escolha compatível com produto, garantias, art. 6 e normas imperativas.
Remédios dependem de pressupostos, violação essencial no art. 25, aviso do art. 26, cura/prazo suplementar, resolução dos arts. 49/64, redução do art. 50 e reparação dos arts. 74 a 77 com previsibilidade/mitigação. Nem toda falha permite resolver imediatamente nem lucros projetados integralmente garantidos. O art. 78 assegura juros, mas não fixa sozinho taxa universal; definir/regime aplicável sem cumulação duplicada. Tratar entregas parciais, suspensão antecipada dos arts. 71 a 73, restituição dos arts. 81 a 84 e conservação dos arts. 85 a 88 quando pertinentes. Responsabilidade por dano à pessoa e propriedade são análises próprias, não cobertas integralmente pela Convenção.

5. IMPEDIMENTO E RESTRIÇÕES. CISG, art. 79, exige pressupostos/prova, comunicação e efeitos delimitados; evento listado (guerra, embargo, pandemia) não exonera automaticamente nem extingue todas as obrigações. Alocação de risco, força maior e hardship devem ter evento, causalidade, aviso razoável, mitigação, negociação, prazo/impasse e consequências válidas; não alteração judicial universal de preço ou afirmar que toda controvérsia de hardship está excluída do art. 79 sem análise. Princípios UNIDROIT ou cláusula-modelo ICC só se escolhidos/pertinentes e com texto verificado, não lei brasileira automaticamente obrigatória.
Verificar licenças, produtos regulados/duplo uso, origem/destino/usuário final e jurisdições com conexão; não aplicar automaticamente toda lista OFAC/UE/EAR a qualquer operação brasileira nem declarar parte não sancionada sem consulta datada e critérios. Lei 12.846 é anticorrupção, não LGPD; Lei 13.709 tem tratamento de dados. Regras estrangeiras dependem de alcance e fatos, com consulta jurídica local quando necessária. Não inventar seguro RCFA obrigatório para todo fabricante/importador: exigibilidade precisa de norma específica do produto/risco. Certificados de origem, sanitário/fitossanitário, invoice, packing list e documento de transporte devem seguir operação/acordo/regime atual, sem lista fixa Form A/EUR.1 para todos.

6. CONFLITOS E SAÍDA. Escolher foro ou arbitragem com consentimento, sede, instituição/regulamento, idioma e normas próprias, sem sugerir ICSID só porque há Estado ou como câmara geral de venda mercantil. Mediação prévia é escolha com urgência e efeitos legais, não etapa obrigatória de toda operação. Sentença arbitral estrangeira e decisão judicial estrangeira têm reconhecimento/homologação próprios; Convenção de Nova Iorque não é tratado de homologação de sentença judicial. CPC, arts. 21 a 25/960 a 965, e Lei 9.307 quando pertinentes, sem lei/foro estrangeiro automaticamente excluir competência exclusiva brasileira. Defina versão linguística de prevalência e comunicações acessíveis.
Entregue minuta numerada ou revisão com razões, decisão sobre CISG/lei complementar, tabela logística resumida, pagamento/documentos, garantias e remédios, risco e checklist de dados/licenças/consentimentos pendentes. Não declarar desembaraço, seguro, banco confirmado, consulta de sanções, registro ou execução em outro país realizados.
[COLE AQUI: (1) o contrato ou minuta a ser analisado(a) OU (2) os dados da operação para elaboração: países das partes, mercadoria, valor estimado, modal de transporte, meio de pagamento pretendido]

## Dicas

• CISG depende de estabelecimentos, âmbito, datas e reservas; signatário não é sinônimo automático de Estado Contratante em vigor.
• Inspeção e aviso do art. 39 não são prescrição nem prazo universal de dez/trinta dias; conferir garantia e exceções dos arts. 40/44.
• Informe termo, versão e local/ponto logístico. Risco da venda, titularidade e responsabilidade do transportador exigem análises separadas.
• Crédito documentário requer apresentação conforme; cobrança documentária não cria por si garantia bancária de pagamento.
• Lei 12.846 é anticorrupção; LGPD é a Lei 13.709. Sanções, licença de produto e seguro obrigatório precisam de conexão e fonte específica.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100052 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
