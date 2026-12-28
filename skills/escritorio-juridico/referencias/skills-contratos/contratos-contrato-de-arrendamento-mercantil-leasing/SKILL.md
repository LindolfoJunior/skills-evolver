---
name: "contratos-contrato-de-arrendamento-mercantil-leasing"
description: "Elabora ou revisa arrendamento mercantil com classificação, partes autorizadas, prazo, contraprestações, opção e VRG distintos, conforme a Lei 6.099 e normas atuais, sem vantagem fiscal ou retomada automática. Use quando: Quando pessoa física ou jurídica pretende usar bem por arrendamento mercantil e comparar compra, devolução ou renovação, para verificar modalidade, instituição, custos, condições e efeitos da operação concreta."
---

# 100024 — Contrato de Arrendamento Mercantil (Leasing) (Contratos)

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

Elabora ou revisa arrendamento mercantil com classificação, partes autorizadas, prazo, contraprestações, opção e VRG distintos, conforme a Lei 6.099 e normas atuais, sem vantagem fiscal ou retomada automática.

## Quando usar

Quando pessoa física ou jurídica pretende usar bem por arrendamento mercantil e comparar compra, devolução ou renovação, para verificar modalidade, instituição, custos, condições e efeitos da operação concreta.

## Prompt

Atue como advogado brasileiro de contratos. Leia documentos, versões, anexos e provas acessíveis; identifique partes, poderes, cliente e interesse protegido, objeto, local, datas e regime aplicável. Separe fato provado, alegação, hipótese e diligência. Não invente norma, jurisprudência, pessoa, dado, laudo, pagamento, entrega, registro ou autorização; obtenha a fonte acessível antes de pedir cópia. Falta essencial exige pergunta objetiva antes da conclusão ou cláusula dependente. Use [PREENCHER] e [VERIFICAR] para lacunas; entregue minuta para revisão profissional e decisão das partes, sem declarar ato externo realizado ou validade garantida.

CONTROLES COMUNS. CC, arts. 104/107/108/113/114/421 a 425, conforme tipo e data. Mora, juros e correção exigem termo, imputação e regime atual, inclusive Lei 14.905/2024; não um por cento ao mês ou cumulação automática de índices. Pena contratual: arts. 408 a 416, natureza, base, proporcionalidade e redução do art. 413, sem porcentagem legal inventada ou duplicação pelo mesmo dano. Foro/CPC, art. 63 atual, ou arbitragem/Lei 9.307 exigem enquadramento próprio. Assinaturas privadas: MP 2.200-2, art. 10, autoria/integridade/aceitação; capítulo II da Lei 14.063 exclui interação privada, não valida universalmente todo documento. Executividade/CPC, arts. 783/784, inclusive § 4º, não equivale a validade: duas testemunhas não são requisito universal nem simples PDF título garantido.

ENQUADRAMENTO. Solicite partes e autorizações, PF/PJ e finalidade, bem/titularidade/aquisição e especificações, entrega/aceitação, modalidade, prazo/vida útil econômica, contraprestações, encargos/taxa equivalente, opção/preço, VRG, manutenção/seguro, uso/riscos, registros e regime fiscal. Leasing não é sinônimo de locação comum, financiamento com garantia fiduciária ou built to suit. Lei 6.099 e CMN 4.977/2021 regem o enquadramento pertinente; a Resolução 2.309/1996 foi revogada desde 1º/1/2022. Sociedades de arrendamento têm CMN 4.976 atual e autorização própria; art. 1º, § 1º, da 4.977 enumera instituições e hipóteses. Não toda empresa pode operar livremente, nem todo desvio torna automaticamente o contrato nulo ou mera venda a prazo. Art. 23 da 4.977 trata do enquadramento tributário. Pessoa física não está universalmente excluída por ausência de atividade econômica; sale-and-lease-back tem regras especiais e arrendatária PJ no art. 11.

MODALIDADE E CLÁUSULAS. Aplicar cumulativamente critérios atuais do art. 4º da CMN 4.977: operacional não se define só por quem faz manutenção; não tem VRG e opção se refere ao valor de mercado, com demais critérios econômicos. Financeiro é a modalidade que não se classifica como operacional no regime. Revisar classificação nos eventos do art. 3º. Não importar prazo de dois/três anos a todo operacional: art. 7º prevê mínimos financeiros conforme vida útil e noventa dias para operacional, com marcos da entrega/aceitação e vencimento. Exercício antecipado da opção tem consequência específica, não qualquer atraso ou detalhe formal.
Distinguir contraprestação, taxa equivalente/encargos, preço de opção e VRG; valor residual garantido não é universalmente preço de aquisição. CMN 4.977, art. 6º, § 2º, e Súmula 293/STJ: antecipar VRG não significa, por si, exercer compra nem descaracterizar leasing. Formalizar termos da opção, renovação e devolução com prazos/documentos convencionados válidos, sem regra universal de compra obrigatória ou pedido sempre anterior ao vencimento. Seguro/manutenção e vícios/risco exigem cláusulas e modalidade, não presunção única. Registro e anotações dependem do bem/regime; não RTD obrigatório indistinto cumulável com Detran para todo efeito.

TRANSPARÊNCIA E TRIBUTOS. Quadro com bem, entrega, duração, pagamentos, fórmula/reajuste, taxas/tributos/tarifas, opção/VRG, manutenção/seguro, cessão e eventos. Conferir CMN 5.004 no seu âmbito, inclusive informação de taxas efetivas/CET quando exigido e liquidação antecipada conforme sujeitos/taxa. Não tomar benefício contábil ou fiscal por resultado garantido: Lei 6.099, art. 11, precisa de enquadramento, regime do contribuinte e legislação fiscal/contábil atual, sem dedução automática de IRPJ/CSLL para PF, Simples ou qualquer operação e sem cálculo sem dados. Não oferecer leasing como necessariamente mais vantajoso que compra.

INADIMPLEMENTO E SAÍDA. Mora, aviso, devolução/recuperação e cobranças têm requisitos e marcos próprios. Não acumular automaticamente todas as vincendas, bem, VRG e indenização sem fundamento ou prestação de contas. Súmula 564/STJ trata saldo no arrendamento financeiro após reintegração e venda, com despesas/encargos pactuados no âmbito do enunciado; não devolução sempre integral do VRG nem retenção irrestrita. Não adaptar ao leasing imobiliário todo rito de fiduciária móvel. No veículo, DL 911, art. 3º, § 15, estende disposições pertinentes à reintegração; isso não transforma todo leasing em alienação fiduciária nem autoriza autotutela privada. Verificar regra atual e prova de mora antes de propor medida, sem retomada garantida ou uso da força por contrato.

ENTREGA. Contrato com campos abertos, quadro financeiro, matriz de opções/custos e requisitos, checklist de autorização, entrega, registro/tributos e prova. Não certificar assinatura, aceitação, pagamento, desconto fiscal ou aquisição do bem sem evidência real.

INPUT: partes/instituição, bem, aquisição e finalidade, modalidade, vida útil/prazo, valor/contraprestações/taxa, opção/VRG, entrega e regime fiscal.

## Dicas

• Resolução CMN 4.977 substituiu a 2.309 desde 2022; modalidade exige os critérios atuais.
• Financeiro e operacional têm prazos mínimos diferentes; PF não é excluída só pelo uso não empresarial.
• VRG, preço da opção e contraprestação são distintos; antecipação não é compra automática.
• Dedução fiscal depende de regime e enquadramento, sem vantagem financeira garantida.
• Recuperação e acerto do VRG exigem fundamento e contas; não acumule bem e todas as verbas automaticamente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100024 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
