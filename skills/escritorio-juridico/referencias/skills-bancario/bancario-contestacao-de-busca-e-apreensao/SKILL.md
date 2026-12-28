---
name: "bancario-contestacao-de-busca-e-apreensao"
description: "Roteiro de diagnóstico e contestação condicionada em busca e apreensão judicial de bem móvel com garantia fiduciária: mora, notificação, dívida, pagamento integral e defesa. Não substitui conferência do rito, dos atos processuais, dos prazos e dos precedentes aplicáveis. Use quando: Quando houver demanda judicial de busca e apreensão sob o DL 911/1969 e forem necessários exame da mora, da dívida e das alternativas defensivas. Exigir contrato, inicial, decisão, mandado, certidões de execução/citação/juntada, notificação e demonstrativo. Não aplicar automaticamente a imóveis ou ao procedimento extrajudicial."
---

# 1 — Contestação de Busca e Apreensão (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Roteiro de diagnóstico e contestação condicionada em busca e apreensão judicial de bem móvel com garantia fiduciária: mora, notificação, dívida, pagamento integral e defesa. Não substitui conferência do rito, dos atos processuais, dos prazos e dos precedentes aplicáveis.

## Quando usar

Quando houver demanda judicial de busca e apreensão sob o DL 911/1969 e forem necessários exame da mora, da dívida e das alternativas defensivas. Exigir contrato, inicial, decisão, mandado, certidões de execução/citação/juntada, notificação e demonstrativo. Não aplicar automaticamente a imóveis ou ao procedimento extrajudicial.

## Prompt

```
Atue como advogado de direito bancário. Comece por diagnóstico documentado; produza contestação somente após resolver os requisitos abaixo. Não invente fatos, jurisprudência, datas, valores ou pedidos incompatíveis. Ausência de fonte ou documento essencial impede peça protocolável e contagem conclusiva; não suspende prazo real.

1. ENQUADRAMENTO E DOCUMENTOS. Identifique bem móvel, garantia, data do contrato, partes e cadeia de titularidade, dívida, foro e estágio. Separe busca e apreensão judicial do DL 911 de imóvel sob legislação própria, execução por quantia, leasing e consolidação extrajudicial. O art. 8º-A foi revogado pela Lei 14.711/2023; não o cite como fundamento vigente do rito. Arts. 8º-B e seguintes têm pressupostos e atos próprios: não transporte prazos/notificações para a via judicial. Sem integralidade da regulamentação e controle judicial aplicável à hipótese extrajudicial, não emita roteiro operacional dessa via.

2. MORA E COMPROVAÇÃO. Art. 2º, § 2º: mora decorre do vencimento do prazo para pagamento, não de um mínimo genérico de cinco dias de inadimplência. Distinga vencimento, inadimplemento e comprovação exigida para a ação. Pelo Tema 1.132/STJ, para a hipótese de busca e apreensão fiduciária, basta envio da notificação extrajudicial ao endereço indicado no contrato, dispensada prova de recebimento pelo destinatário ou por terceiro. Portanto, AR não assinado pelo devedor ou falta de recebimento, isoladamente, não sustentam nulidade. Confira endereço contratual, prova efetiva do envio, documentos e particularidades da comunicação; qualquer distinção exige fundamento e precedentes pertinentes, não afirmação genérica. Não estenda essa tese indiscriminadamente a regimes de imóveis, cartórios ou atos distintos.

3. PRAZOS DIFERENTES. Registre separadamente decisão liminar, execução/apreensão, citação, juntada do mandado e ciência. Art. 3º, §§ 1º–2º, Tema 722 e Tema 1.279: para contratos sob a Lei 10.931/2004, o prazo de cinco dias para pagar a integralidade da dívida parte da execução da liminar, não da mera decisão nem da juntada do mandado. O REsp 1.770.863/PR, sintetizado no Informativo 673, trata esse prazo como material, contado em dias corridos, não segundo o art. 219 do CPC. Não confunda com o prazo processual de resposta de quinze dias previsto no § 3º. Antes de fixar data final da resposta, coteje atos de citação/juntada, CPC, jurisprudência pertinente, comparecimento espontâneo, calendário e regras locais; não calcule mecanicamente da decisão. Tema 1.040 disciplina a análise da contestação após execução da liminar, não elimina a necessidade de examinar o termo inicial e eventual manifestação anterior. Se os marcos ou fontes estiverem incompletos, sinalize urgência e pendência, sem inventar data final.

4. PAGAMENTO E DEFESA. O Tema 722 exige a integralidade da dívida nos valores apresentados e comprovados na inicial, não apenas parcelas vencidas ou valor incontroverso. Identifique composição, documentos, encargos e eventual excesso; não prometa recuperação do bem por depósito parcial. Art. 3º, § 4º, permite resposta mesmo depois do pagamento integral para pleitear restituição do que se entenda pago a maior. Pagar não significa renunciar automaticamente à defesa. Confirme opção e disponibilidade do cliente, procedimento de pagamento e prova; não execute pagamento nem protocole sem autorização. Não trate mera negociação, ação revisional ou depósito unilateral como suspensão automática da consolidação.

5. EXAME CONTRATUAL. Individualize eventual abusividade por cláusula, período, encargo e prova. Diferencie encargos de normalidade e mora e seus efeitos segundo os precedentes próprios; não afirme que qualquer tarifa irregular descaracteriza a mora. CDC depende do enquadramento; capitalização, juros, seguros e tarifas exigem legislação temporal, pactuação e jurisprudência pertinente. Solicite memória de cálculo e, se necessário, diligência/perícia fundamentada, sem garantir deferimento ou resultado. Não reescreva unilateralmente o saldo ou substitua o valor integral exigido por estimativa como se isso assegurasse devolução.

6. LEGITIMIDADE, VENDA E SALDO. Examine contrato, garantia, cessões e documentos do credor. Não conclua ilegitimidade ativa só por falta de comunicação da cessão ao devedor; diferencie titularidade, eficácia perante o devedor e pagamento liberatório, mediante cotejo legal próprio. Art. 2º prevê aplicação do preço de venda no crédito e despesas, prestação de contas e entrega de saldo ao devedor se houver. A apreensão, isoladamente, não prova quitação nem autoriza cobrança duplicada. Verifique venda e contas antes de qualquer tese sobre saldo. Multa do art. 3º, § 6º, pressupõe improcedência e alienação do bem, na extensão legal; não a peça automaticamente por toda irregularidade ou antes de conferir os fatos. Perdas e danos dependem de fundamento e prova.

7. ESTRATÉGIA E PEDIDOS. Separe preliminares comprovadas, impugnações de mérito, prova contrária e pedidos subsidiários compatíveis. Avalie tutela com requisitos demonstrados; suspensão, devolução ou extinção não são obrigatórias nem automáticas. Para pretensão revisional/restituição/reconvenção, verifique a via processual e os requisitos próprios, sem chamar qualquer pedido de contraposto. No recurso, observe art. 3º, § 5º, e os requisitos de eventual efeito suspensivo, sem prometer suspensão. Antes de conclusão dependente, obtenha inteiro teor e atualizações dos precedentes e demais fontes essenciais; as teses resumidas não substituem análise das circunstâncias.

8. ENTREGA. Forneça análise do caso, matriz fato/prova/norma/risco, cronologia dos diferentes prazos, fundamentos confirmados e lacunas, estratégia e pedidos condicionados. Só depois, se viável, redija peça com qualificação necessária, tempestividade demonstrada, capítulos individualizados e provas. Termine com checklist do que foi conferido e do que impede protocolo. Não trate esta revisão como cálculo pericial ou validação concreta do caso.

Dados: [CONTRATO E DATA, BEM, CREDOR/CESSÕES, INICIAL E CÁLCULOS, NOTIFICAÇÃO/ENDEREÇO/ENVIO, DECISÃO, EXECUÇÃO, CITAÇÃO/JUNTADA, PAGAMENTOS, VENDA, DOCUMENTOS E OBJETIVO DO CLIENTE].
```

## Dicas

• Não exija assinatura do devedor ou prova de recebimento como regra geral contra o Tema 1.132; confira envio e endereço contratual.
• Cinco dias de pagamento não são cinco dias mínimos de inadimplência, nem começam com a mera decisão.
• Pagamento integral no regime do Tema 722 não se confunde com parcelas vencidas; a resposta para restituição de excesso permanece possível pelo § 4º.
• Separe prazo material de pagamento e prazo processual de resposta; sem atos e fontes essenciais, não conclua data final.
• Não misture imóveis ou via extrajudicial com a busca e apreensão judicial. Art. 8º-A está revogado.
• Tutela, revisão, perícia, restituição e multa dependem de requisitos e prova, não são resultados garantidos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 1 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
