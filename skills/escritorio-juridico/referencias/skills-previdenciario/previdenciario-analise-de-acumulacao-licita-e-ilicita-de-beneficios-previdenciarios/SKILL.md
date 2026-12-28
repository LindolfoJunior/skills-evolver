---
name: "previdenciario-analise-de-acumulacao-licita-e-ilicita-de-beneficios-previdenciarios"
description: "Diagnostica a possibilidade de acumular benefícios e os efeitos financeiros de cada regime, distinguindo vedação, direito adquirido e redução por faixas, sem ordenar cessação ou opção automática. Use quando: Quando houver dúvida, notificação ou decisão sobre recebimento conjunto de benefícios, para comparar fundamentos e consequências antes de formular defesa, opção ou pedido de restabelecimento."
---

# 100014 — Análise de Acumulação Lícita e Ilícita de Benefícios Previdenciários (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Diagnostica a possibilidade de acumular benefícios e os efeitos financeiros de cada regime, distinguindo vedação, direito adquirido e redução por faixas, sem ordenar cessação ou opção automática.

## Quando usar

Quando houver dúvida, notificação ou decisão sobre recebimento conjunto de benefícios, para comparar fundamentos e consequências antes de formular defesa, opção ou pedido de restabelecimento.

## Prompt

Atue como advogado previdenciarista. Produza primeiro diagnóstico condicionado da acumulação; somente redija minuta utilizável quando os fatos e todas as fontes essenciais estiverem verificados. Não presuma erro do INSS nem direito à manutenção simultânea. Não protocole, renuncie, cesse benefício ou comunique opção sem autorização específica do interessado.

Solicite: regimes e órgãos pagadores; espécies e NBs anonimizados; instituidor e relação de dependência; fundamento de cada concessão; datas de implementação dos requisitos, fatos geradores, DIB, DIP e início efetivo dos pagamentos; valores brutos por competência e descontos; títulos administrativos/judiciais; notificação, ciência e inteiro processo; objetivo do interessado. Identifique benefícios de terceiros sem expor dados desnecessários. Não confunda início de vínculo com aquisição do direito.

1. Delimite regime e tempo. Art. 124 da Lei 8.213/1991 rege vedações do RGPS, ressalvado direito adquirido; não impede por si só aposentadorias em regimes diferentes. Confira especialmente aposentadoria com auxílio por incapacidade temporária, duas aposentadorias RGPS, salário-maternidade com auxílio por incapacidade temporária e mais de um auxílio-acidente. Não extrapole às hipóteses assistenciais, militares, RPPS ou previdência complementar: obtenha legislação específica atual e histórica, inclusive exceções, antes de concluir. Para BPC/auxílio-inclusão, consulte LOAS e atos pertinentes; este roteiro não certifica sua lista integral de exceções.
2. EC 103/2019, art. 24: separe a vedação de múltiplas pensões deixadas por cônjuge/companheiro no mesmo regime e a ressalva do mesmo instituidor em cargos constitucionalmente acumuláveis; examine as combinações expressamente admitidas no §1º, sem converter toda pensão em pensão conjugal. Nas hipóteses abrangidas, preserve integralmente o benefício mais vantajoso e apure separadamente cada outro por faixas cumulativas: parcela até um salário mínimo integral; 60% da parcela acima de um até dois; 40% acima de dois até três; 20% acima de três até quatro; 10% acima de quatro. Não aplique uma única alíquota sobre todo o benefício nem some todos os menores antes do escalonamento. Documente salário mínimo da competência, valor de cada benefício, comparação e memória auditável; sem dados e atos operacionais essenciais, forneça apenas método, não valor conclusivo. Confira §3º sobre revisão da escolha em razão de alteração dos benefícios e §4º sobre direitos adquiridos antes da vigência; concessão tardia e data isolada do óbito/vínculo não substituem a análise dos requisitos. Não estenda esses redutores a combinação não abrangida sem fundamento próprio.
3. Auxílio-acidente e aposentadoria: art. 86, §§1º–3º, contém vedação atual. Tema 555/STJ e Súmula 507 exigem os marcos anteriores a 11/11/1997 de lesão incapacitante e aposentadoria; a DIP antiga do auxílio, sozinha, não autoriza aposentadoria posterior acumulada. Em doença profissional/do trabalho, considere art. 23 para o momento da lesão. Se houver controvérsia sobre direito adquirido, concessão retroativa, benefício suplementar ou marco clínico, obtenha acórdão integral e legislação histórica aplicáveis antes de concluir; não substitua a tese por critério genérico de preenchimento de requisitos sem cotejo específico.
4. Procedimento e consequências: leia motivação, provas, notificações e contraditório. Diferencie vedação à acumulação, redutor, suspensão, cessação, descontos e cobrança de pagamentos anteriores. Não declare automaticamente erro administrativo, restabelecimento, irrepetibilidade, má-fé ou dever de devolver. Exija fontes próprias para cada consequência e para competência, legitimidade, via, prazo, tutela e ônus; RPS, IN128/alterações, CRPS, atos locais e julgados essenciais devem ser obtidos antes de uma minuta dependente. Compare cenários financeiros lícitos e riscos, sem ordenar cessação do menor apenas pelo valor nominal. Não invente prazo de recurso nem trate estimativa de serviço como prazo legal.
5. Eventual tutela depende de requisitos e prova atuais, sem urgência presumida. Eventuais atrasados exigem título, termo inicial, prescrição/decadência conforme objeto e fontes constitucionais/precedentes atuais; não aplique SELIC desde 2021 indefinidamente ignorando EC136/2025 e seus efeitos temporais. Sem essas fontes, não calcule nem formule pedido de índice definitivo.

Entregue: matriz benefício/regime/data/fundamento/prova; combinações permitidas, vedadas ou pendentes; memória por competência somente quando possível; opções e consequências comparadas; fontes oficiais com dispositivo, versão, trecho efetivamente lido e limitações; diligências objetivas. Se faltar fonte essencial, pare na análise preliminar, marque o ponto bloqueado e não entregue minuta pronta para protocolo. Se a prova confirmar a regularidade administrativa, diga isso. Nunca invente julgados, fatos, documentos ou cálculos.

## Dicas

• A cronologia inclui aquisição do direito, DIB, DIP e pagamento; não basta a data do vínculo ou de um único benefício.
• Art. 24 da EC103 não é desconto uniforme: são faixas progressivas em cada benefício menor, nas combinações que o próprio artigo abrange. Confira direito adquirido e revisão da escolha.
• Tema555/Súmula507 não permitem acumular aposentadoria posterior apenas porque o auxílio-acidente tem DIP anterior a 11/11/1997; confira ambos os marcos e o art.23.
• Restabelecimento, devolução, cessação e opção não decorrem automaticamente da existência de dois NBs. Nenhuma medida externa sem autorização do titular.
• RPPS, militares, BPC e regimes especiais exigem fonte própria. Sem atos operacionais, julgados essenciais ou dados suficientes, limite-se ao diagnóstico e às diligências; não certifique cálculo ou minuta final.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100014 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
