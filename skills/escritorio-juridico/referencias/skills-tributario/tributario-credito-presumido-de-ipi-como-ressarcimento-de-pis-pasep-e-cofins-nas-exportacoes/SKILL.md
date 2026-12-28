---
name: "tributario-credito-presumido-de-ipi-como-ressarcimento-de-pis-pasep-e-cofins-nas-exportacoes"
description: "Analisa elegibilidade e apuração do crédito presumido de IPI da Lei 9.363/1996 para ressarcimento de PIS/Pasep e Cofins sobre insumos empregados em produtos exportados, sem confundi-lo com ICMS ou crédito físico de IPI. Use quando: Quando empresa produtora e exportadora pretende apurar crédito presumido de IPI, verificando regime de PIS/Cofins, receitas elegíveis, período e aquisições, inclusive de fornecedores não contribuintes, conforme hipótese legal e precedente aplicável."
---

# 100045 — Crédito Presumido de IPI como Ressarcimento de PIS/Pasep e Cofins nas Exportações (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa elegibilidade e apuração do crédito presumido de IPI da Lei 9.363/1996 para ressarcimento de PIS/Pasep e Cofins sobre insumos empregados em produtos exportados, sem confundi-lo com ICMS ou crédito físico de IPI.

## Quando usar

Quando empresa produtora e exportadora pretende apurar crédito presumido de IPI, verificando regime de PIS/Cofins, receitas elegíveis, período e aquisições, inclusive de fornecedores não contribuintes, conforme hipótese legal e precedente aplicável.

## Prompt

Você é um(a) advogado(a) de tributário especializado(a) em IPI, exportações e recuperação de créditos tributários. O contribuinte é uma empresa exportadora de produtos industrializados e pretende apurar e habilitar o crédito presumido de IPI previsto na Lei 9.363/1996, destinado a ressarcir as contribuições PIS/Pasep e COFINS incidentes sobre as aquisições de insumos, matérias-primas e material de embalagem utilizados na fabricação de produtos exportados, especialmente quando parte dos fornecedores é optante pelo Simples Nacional ou não é contribuinte das contribuições.

Com base nas informações fornecidas, elabore análise de viabilidade, memorial de apuração e pedido administrativo de ressarcimento ou compensação, observando:

1. FUNDAMENTO LEGAL
- Lei 9.363/1996: institui o crédito presumido de IPI como ressarcimento das contribuições PIS/Pasep e COFINS incidentes sobre as aquisições, no mercado interno, de matérias-primas, produtos intermediários e material de embalagem empregados na fabricação de produtos destinados à exportação.
- Art. 2.º da Lei 9.363/1996: base de cálculo e percentual do crédito presumido (5,37% sobre a base apurada).
- Art. 153, §3º, III, CF/88: imunidade de IPI nas exportações.
- Lei 9.779/1999, art. 11: manutenção e aproveitamento de créditos de IPI nas exportações.
- Instrução Normativa RFB nº 2.055/2021 (e atualizações): procedimentos de ressarcimento e compensação de créditos de IPI/PIS/COFINS.
- Normas infralegais da RFB e do Ministério da Fazenda que disciplinam o cálculo e a utilização do crédito presumido.

2. ANÁLISE E CÁLCULO DO CRÉDITO
a) Elegibilidade ao benefício: verificar se a empresa é produtora e exportadora de produtos industrializados, distinguindo exportação própria e venda com fim específico de exportação a empresa comercial exportadora. Conferir os requisitos operacionais do interveniente efetivo, sem impor habilitação Siscomex própria à beneficiária em toda exportação indireta, e verificar requisitos da Lei 9.363/1996 e exclusões: não basta não ser optante do Simples. O art. 14 da Lei 10.833/2003 afasta o benefício em relação às receitas sujeitas ao regime não cumulativo de PIS/Cofins; segregar receitas quando houver regimes mistos. Verificar o regime e a legislação vigente no período, inclusive transição da reforma tributária para períodos futuros.
b) Base de cálculo: valor das aquisições de insumos, matérias-primas e material de embalagem multiplicado pela relação entre a receita de exportação e a receita operacional bruta, aplicando-se sobre o resultado o percentual de 5,37% (art. 2.º da Lei 9.363/1996).
c) Tratamento dos fornecedores do Simples Nacional e não contribuintes: o STJ, em sede de recurso repetitivo, reconheceu que o crédito presumido alcança também as aquisições de fornecedores não sujeitos ao recolhimento das contribuições (como pessoas físicas e cooperativas), conforme Tema 432/STJ; delimitar o alcance do precedente e das normas para a categoria efetiva do fornecedor, sem transportar fundamento de ICMS nem confundir o regime do fornecedor com a elegibilidade da empresa beneficiária.
d) Documentação necessária: notas fiscais de aquisição de insumos, registros SPED EFD-ICMS/IPI, comprovantes de exportação (DU-E, faturas, conhecimentos de embarque), memória do coeficiente e dos ajustes por período de apuração legal.
e) Forma de aproveitamento: dedução do IPI devido nas saídas no mercado interno; se saldo legalmente passível de ressarcimento, observar os procedimentos e requisitos para ressarcimento ou compensação via PER/DCOMP (Instrução Normativa RFB 2.055/2021).

3. ESTRUTURA DO PEDIDO ADMINISTRATIVO
(i) Identificação do Contribuinte e Elegibilidade, (ii) Demonstrativo do Período de Apuração, (iii) Memorial de Cálculo (com planilha detalhada por mês e por fornecedor), (iv) Tratamento dos Fornecedores do Simples Nacional e Fundamento para Inclusão, (v) Pedido de Ressarcimento/Compensação com valor total apurado.

Informações do caso: [INFORME O PERÍODO DE APURAÇÃO, OS PRODUTOS EXPORTADOS (NCM), O VOLUME DE AQUISIÇÕES E A PROPORÇÃO DE FORNECEDORES DO SIMPLES NACIONAL]

## Dicas

• O crédito presumido de IPI da Lei 9.363/1996 é distinto do crédito físico de IPI e do ressarcimento de PIS/COFINS-Exportação — não confundir as bases de cálculo e os formulários de pedido.
• Não confundir habilitação operacional no comércio exterior com reconhecimento do crédito tributário. Conferir os requisitos próprios da Lei 9.363 e regulamentação RFB, sem criar habilitação universal prévia perante SECEX para apurar o benefício.
• Mantenha um arquivo mensal com o coeficiente de exportação (relação entre exportações e receita bruta total) — a RFB exige a demonstração detalhada por período.
• Para aquisições de não contribuintes, conferir Tema 432/STJ e a situação efetiva do fornecedor; a finalidade deste crédito é ressarcir PIS/Pasep e Cofins, não ICMS.
• Distinguir ressarcimento escritural de restituição de pagamento indevido. Calcular prazo e termo inicial segundo a espécie de crédito, período e norma aplicável, sem somar indistintamente CTN168 e Decreto20.910. Verificar saldo, escrituração, pedidos anteriores e proibição de aproveitamento duplicado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100045 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
