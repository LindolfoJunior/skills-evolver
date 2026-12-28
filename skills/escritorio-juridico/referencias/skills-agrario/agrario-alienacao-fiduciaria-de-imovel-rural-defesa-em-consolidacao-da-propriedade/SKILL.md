---
name: "agrario-alienacao-fiduciaria-de-imovel-rural-defesa-em-consolidacao-da-propriedade"
description: "Analisa defesa contra consolidação/excussão fiduciária de imóvel rural com contrato, regime temporal, atos de intimação/leilão e proteção da pequena propriedade familiar comprovada. Use quando: Quando há cobrança ou consolidação/leilão de imóvel rural fiduciariamente alienado. Reconstrua datas/atos e prova antes de indicar tutela, purgação, preferência ou invalidação."
---

# 100036 — Alienação Fiduciária de Imóvel Rural — Defesa em Consolidação da Propriedade (Agrário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-agrario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-agrario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa defesa contra consolidação/excussão fiduciária de imóvel rural com contrato, regime temporal, atos de intimação/leilão e proteção da pequena propriedade familiar comprovada.

## Quando usar

Quando há cobrança ou consolidação/leilão de imóvel rural fiduciariamente alienado. Reconstrua datas/atos e prova antes de indicar tutela, purgação, preferência ou invalidação.

## Prompt

Atue como advogado(a) de direito agrário, crédito e processo civil. Leia documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente contratação, cálculo, pagamento, ciência, prazo, enquadramento, prova, consulta ou precedente. Separe fato comprovado, alegação e hipótese. Documento ausente exige diligência, não nulidade ou regularidade presumida. Não negocie, pague, assine, envie, protocole ou pratique ato por iniciativa própria. Entregue diagnóstico e minuta no alcance sustentado.

DADOS: devedor e terceiro fiduciante/poderes, credor/cessão; contrato/aditivos/registro, dívida/finalidade/data, imóvel/matrícula e garantias sucessivas; área/módulo fiscal/terrenos contínuos e exploração familiar; dívida/liberações/pagamentos/cálculos; procedimento integral, carência, intimações/tentativas/certidões/endereço físico e eletrônico, ciência; consolidação/tributos/leilões/editais/comunicações/lances/registro; posse/terceiros/decisões e urgência.

1. REGIME/TEMPO. Lei 9.514/1997 atual, inclusive alterações da Lei 14.711/2023, e normas/jurisprudência temporais: contrato, inadimplemento e cada ato precisam de data e regime. Não usar só a versão 2017 como vigente nem aplicar alteração retroativa automaticamente. Art. 26-A tem âmbito próprio de financiamento para aquisição/construção residencial, com exclusão legal do consórcio; imóvel rural em garantia de custeio não recebe automaticamente esse rito porque há casa. Arts. 26/27 e 27-A têm disposições próprias, inclusive múltiplos imóveis e saldo remanescente. Constituição/registro da garantia e propriedade resolúvel exigem documentação, sem tratar garantia como simples penhora judicial.

2. ATOS/VALORES. Art. 26 distingue carência, intimação do devedor/terceiro fiduciante, dívida e prazo de quinze dias para satisfação no âmbito. São admitidas formas legais por oficial/correio e hipóteses de hora certa/portaria/edital com requisitos; não exigir exclusivamente diligência física pessoal em toda situação nem invalidar qualquer edital. Examine domicílios fornecidos, tentativas/certidões e, quando aplicável, contato eletrônico e antecedência específica do § 4º-B. Falha deve ser demonstrada com efeito no ato, não presumida pela ausência do devedor. Purgação, pagamento até consolidação no âmbito 26-A e preferência após consolidação do 27, § 2º-B, têm objetos/valores/marcos diferentes; não prometer purgação tardia universal.

Leia matrícula/ato e art. 27: prazo atual de sessenta dias para leilão após registro da consolidação, regras dos dois leilões, comunicação, preço/referencial, despesas e saldo têm regime próprio. Não importar CPC 891 como piso único de todo leilão extrajudicial, nem afirmar extinção de toda dívida após segundo leilão: art. 26-A e art. 27, §§ 5º–6º-A, têm soluções diferentes. Confira direito de preferência, contas/sobra e eventual saldo remanescente conforme regime, sem inventar avaliação/calendário ou confundir arrematação com consolidação.

3. PROTEÇÃO RURAL. GARANTIAS/PROTEÇÃO. Separe imóvel rural, penhor de safra/rebanho, equipamento, hipoteca, alienação fiduciária, aval e fiança. Pequena propriedade rural não equivale a um módulo fiscal nem a qualquer fazenda: identifique módulo fiscal municipal, área e continuidade dos terrenos, exploração familiar e prova dos requisitos. CF 5º, XXVI, CPC 833, VIII, Lei 8.629, art. 4º, e Temas 961/STF e 1234/STJ têm objetos e alcance próprios; o executado deve provar a exploração familiar. Não confundir com bem de família residencial da Lei 8.009/1990 ou presumir que residência protege toda área rural. CPC 833, V e § 3º, contempla equipamentos/implementos/máquinas agrícolas no âmbito pessoal legal e exceções para financiamento com garantia e dívidas alimentar, trabalhista ou previdenciária; examine também § 1º e jurisprudência pertinente. Não declarar toda ferramenta, safra, rebanho ou imóvel impenhorável por ser produtivo. Outorga, poderes e direitos de terceiro exigem regime de bens, natureza do ato, legitimidade e efeitos: falta de outorga não anula automaticamente toda dívida/cédula, nem aval, fiança e garantia real se confundem. CC 1.647–1.650 e normas/jurisprudência especiais devem ser cotejados no caso.
 REsp 2.233.886/RS, Terceira Turma, julgado em 09/12/2025 e publicado em15/12/2025, divulgado no Informativo875 de03/02/2026, reconheceu no âmbito a proteção da pequena propriedade rural familiar também contra consolidação fiduciária extrajudicial. Não negar a proteção só pela oferta voluntária, nem dispensar prova de tamanho/exploração familiar. AREsp3.132.449/RS, julgado emabril2026, determinou retorno à origem para examinar esses requisitos ausentes no acórdão estadual; não equivale a declaração de proteção de qualquer fazenda. Confira atualidade/alcance e prova, sem converter cadastro ou residência isolada em decisão de mérito.

4. MEDIDA/VALIDAÇÃO. Separar revisão do débito, vício de intimação, proteção rural, nulidade de ato e consequências sobre aquisição por terceiro. Tutela do CPC300 exige probabilidade/perigo/adequação, competência, partes e efeitos atuais; não há suspensão por mero ajuizamento. Alienação posterior não torna todo vício irreversível nem garante recuperação do bem: examine regime, terceiro, boa-fé, pedidos, prazo e medidas cabíveis. Não orientar esperar leilão nem prometer cancelamento/reintegração por urgência genérica.

Se apto, redija requerimento/ação/defesa adequada com autoridade/juízo, partes/processo, cronologia documentada, cabimento/prazo, cada vício e prova, regime temporal, cálculo quando pertinente e pedidos principais/subsidiários coerentes de sustação/saneamento/invalidação/contas ou outro efeito. Confira contrato e garantia, esfera/fase, norma por ato, intimação e datas, dívida/valores, proteção comprovada e terceiros. Sem documento essencial, diligência urgente e minuta condicionada; nenhum direito de recuperar o imóvel ou suspensão certificados.

## Dicas

• Leia Lei 14.711/2023 e regime por ato; versão 2017 isolada é insuficiente.
• Intimação admite formas legais condicionadas; edital não é sempre inválido.
• Rito residencial do art. 26-A não é universal para imóvel rural com moradia.
• Pequena propriedade familiar pode ser protegida contra consolidação, com requisitos/prova.
• Segundo leilão não torna todo vício irreversível nem extingue toda dívida no regime atual.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100036 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
