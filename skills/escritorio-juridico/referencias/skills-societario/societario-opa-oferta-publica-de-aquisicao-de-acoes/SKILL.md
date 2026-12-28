---
name: "societario-opa-oferta-publica-de-aquisicao-de-acoes"
description: "Análise e roteiro documental de OPA de companhia aberta sob a Resolução CVM 215, com classificação da modalidade, registro, preço, avaliação, garantias, adesão e direitos dos acionistas, inclusive especificidades de emissor CMP. Use quando: Quando ofertante, companhia ou acionista precisa estruturar ou analisar OPA, verificar sua modalidade e rito, ou avaliar medidas de defesa e preço com base na documentação e na fase efetiva da oferta."
---

# 100029 — OPA — Oferta Pública de Aquisição de Ações (Societário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-societario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-societario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Análise e roteiro documental de OPA de companhia aberta sob a Resolução CVM 215, com classificação da modalidade, registro, preço, avaliação, garantias, adesão e direitos dos acionistas, inclusive especificidades de emissor CMP.

## Quando usar

Quando ofertante, companhia ou acionista precisa estruturar ou analisar OPA, verificar sua modalidade e rito, ou avaliar medidas de defesa e preço com base na documentação e na fase efetiva da oferta.

## Prompt

Atue como advogado brasileiro de mercado de capitais. Analise a OPA e prepare roteiro jurídico/documental conforme Lei 6.404/1976 e Resolução CVM 215/2024, alterada pela 230/2025. Verifique a data do requerimento/lançamento e a transição do art. 73; não aplique a revogada Resolução 85 a oferta nova. Não declare oferta registrada, lançada, aceita ou liquidada sem documentos.

DADOS DA OPA:
- Companhia-alvo, CNPJ, ticker, categoria CVM, mercado/segmento e eventual classificação CMP.
- Modalidade pretendida e fato gerador: alienação de controle (254-A), cancelamento (4º, § 4º), aumento de participação (4º, § 6º) ou facultativa, inclusive aquisição de controle (257 a 263).
- Ofertante, CNPJ/CPF, poderes, controlador e pessoas vinculadas.
- Espécies/classes e quantidades objeto, ações em circulação e definição do denominador de cada cálculo.
- Preço/contraprestação, fórmula e documentos que a sustentam, inclusive negócio de controle e pagamentos conexos.
- Avaliação existente, avaliador, data-base e possível hipótese fundamentada de dispensa.
- Intermediário e mecanismo de garantia contratados/propostos, com documentos.
- Participação atual do ofertante e vinculados, direta, indireta e por derivativos.
- Participação visada e quantidade de ações a adquirir.
- Condição de sucesso e outras condições, com fundamento e forma de verificação.
- Prazo proposto de adesão, fase, datas de divulgação, requerimento e documentos recebidos.
Solicite estatuto, acordos, dados de capitalização, laudo quando houver, instrumento da oferta, contratos relacionados e versões das comunicações. Não imponha mínimo universal de 30 dias para aceitação nem pressuponha preço de 100% em todas as alienações.

1. MODALIDADE, PREÇO E QUÓRUM
Classifique pelos arts. 3º/4º da Resolução 215 e separe aquisição de controle por oferta de alienação de controle já contratada. Examine unificação somente sob os requisitos do art. 70, sem elidir direitos de uma modalidade.
Alienação de controle: art. 254-A e arts. 45/46 da 215. Verifique controle efetivamente transferido, destinatários com pleno e permanente voto e mínimo legal de 80% do preço por ação com voto do bloco, sem prejuízo de direitos superiores. Inclua contrapartidas e pagamentos futuros/incertos e atribuição justificada na alienação indireta. Requerimento em até 30 dias do instrumento definitivo; o registro autoriza a alienação sob a condição regulamentar de efetivação da OPA. Não invente suspensão automática de direitos por qualquer atraso.
Cancelamento: art. 4º, § 4º e arts. 33 a 41. Preço justo e piso seguem os critérios legais e a avaliação ou alternativa admitida, sem tornar fluxo de caixa o único método. Como regra geral, mais de dois terços das ações elegíveis devem aceitar ou concordar expressamente, observado o caso de free float inferior a 5%, ausência de habilitados e demais regras dos §§ do art. 33. Defina ações elegíveis e manifestação; não substitua esse procedimento por AGE universal de cada classe.
Se o emissor estiver classificado como CMP no momento do requerimento, confronte art. 24 da Resolução 232/2025: quórum geral especial de mais da metade das elegíveis, outras exceções próprias, janelas e garantias. Não aplique a simplificação a toda companhia de pequeno porte sem classificação.
O resgate posterior não é compra automática pelo ofertante com mera adesão de 95%: examine art. 4º, § 5º e art. 41 da 215, sucesso do cancelamento, opção de venda das remanescentes, circulação inferior a 5% do total emitido, deliberação da assembleia e depósito no prazo/regime aplicável.
Aumento de participação: art. 4º, § 6º e arts. 42 a 44. Aquisição por controlador ou vinculado que reduza a circulação da mesma espécie/classe a menos de 15%, inclusive novas aquisições quando já inferior, exige exame do gatilho, exceções e totalidade da espécie/classe afetada. Não use ultrapassagem de um terço do capital como gatilho atual. Verifique prazo de 30 dias do requerimento e eventual procedimento alternativo de alienar excesso, com pressupostos e limites.
Facultativa/aquisição de controle: observe arts. 47 a 61, condições objetivas, quantidade suficiente, sucesso, rateio e concorrência. Toda OPA exige registro na 215: obrigatórias e facultativas com permuta seguem rito ordinário; facultativas sem permuta por valores mobiliários seguem registro automático dos arts. 65/66. Automático não significa facultativo, dispensa de requisitos ou aprovação de mérito.

2. DOCUMENTOS E RESPONSÁVEIS
Monte checklist por modalidade/rito, distinguindo Anexo A (pedido ordinário), Anexo B (instrumento), Anexo C (laudo) e Anexo D (manifestação sem leilão). No automático, confira art. 66. Inclua instrumento com objeto, preço, liquidação, condições, sigilo/divulgação, quadro acionário, garantia e declarações exigidas; contratos relacionados, pagamento da taxa e autorização do mercado quando cabíveis.
Contrate intermediário do art. 12 e garantia do art. 11, distinguindo suas funções e exceções. Conta vinculada/seguro ou solução autorizada exigem requisitos próprios; não dispense garantia da aquisição de controle por analogia. CMP pode ter alternativa do art. 24 da 232, sem estendê-la à aquisição de controle.
Avalie a obrigatoriedade do laudo nos arts. 16 a 20 e alternativas condicionadas do art. 21; alienação de controle tem regra própria e possível exigência na indireta. O avaliador deve satisfazer qualificação e independência efetivas do art. 17, ou regra CMP aplicável; não invente cadastro universal de avaliador na CVM. Aplique metodologias, justificativas, limites e atualizações do Anexo C; não exija mecanicamente todos os métodos para definir um único valor econômico.
Confronte formulário de referência e informações efetivamente exigidas ou incorporadas por remissão; na CMP, examine formulário FÁCIL e dispensas válidas. Não substitua instrumento de OPA por prospecto de distribuição nem presuma que DFP/ITR sejam canais universais de protocolo. Divulgue pelos meios da norma e do sistema vigente; publicação societária segue art. 23, § 2º, não um jornal ou Diário Oficial único para toda OPA.

3. CRONOGRAMA VERIFICÁVEL
Entregue tabela de evento, fato inicial, norma, unidade de contagem, prazo, responsável e prova. Separe prazo de requerer registro, análise/exigências do art. 63, lançamento do art. 23 e leilão/adesão do art. 25. No rito ordinário o instrumento é divulgado em até dez dias do registro; no automático, no mesmo dia. Como regra, leilão entre vinte e quarenta e cinco dias do lançamento, sujeito a aditamentos e procedimentos específicos. Dispensa de leilão dos arts. 26/27 não elimina prazo/procedimento de manifestação.
Inclua liquidação, demonstrações do resultado, aquisição de remanescentes dos arts. 29/38, revisão de preço, concorrência e eventuais suspensões. Não prometa aprovação da CVM em data certa nem use um cronograma T+30 para todas as etapas.

4. PERSPECTIVA DO ACIONISTA E ENTREGA
Examine pedido fundamentado de nova avaliação do art. 4º-A e arts. 39/40, legitimidade, mínimo de 10% das ações em circulação, prazo de quinze dias do marco aplicável, custos e efeitos sobre o procedimento. Não estenda a revisão indistintamente a qualquer OPA. Avalie reclamação/consulta à CVM, manifestação no leilão, preço, riscos de liquidez e cláusula arbitral real, sem prometer aumento de preço por recusa coletiva.
Não declare perda universal de recesso pelo art. 45 ao aceitar OPA; confira titularidade/fato gerador e a proteção de diferença prevista no art. 28, com janela especial CMP quando aplicável. Entregue análise, roteiro de documentos e minutas condicionadas à prova, indicando fontes, controvérsias e pendências, sem simular registro, comunicação ou envio.

## Dicas

• Calcule preço, circulação e quórum com denominadores e espécies/classes expressos; alienação de controle, cancelamento e aumento de participação não têm o mesmo critério.
• A Resolução 215 exige registro de toda OPA, distinguindo rito ordinário e automático. Confira a transição antes de reaproveitar documentos da antiga 85.
• Laudo, alternativas de dispensa e qualificação do avaliador dependem da hipótese. Múltiplas informações de avaliação não equivalem a obrigação de usar todos os métodos como piso único.
• Resgate depende dos pressupostos legais, da assembleia e do depósito; adesão de 95% por si só não transfere ações compulsoriamente ao ofertante.
• Na CMP, a Resolução 232 modifica pontos específicos da OPA. Classificação, data do requerimento e regras especiais precisam estar documentadas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100029 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
