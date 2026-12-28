---
name: "previdenciario-defesa-em-cessacao-de-beneficio-por-alegacao-de-acumulacao-vedada-pelo-inss"
description: "Examina cessação ou suspensão motivada por acumulação de benefícios e estrutura defesa apenas quando sustentada pelo regime, cronologia e provas, distinguindo vedação, redução, opção e cobrança. Use quando: Quando houver notificação ou decisão do INSS sobre recebimento conjunto, para conferir sua regularidade e avaliar defesa, recurso ou via judicial antes de adotar qualquer opção ou renúncia."
---

# 100031 — Defesa em Cessação de Benefício por Alegação de Acumulação Vedada pelo INSS (Previdenciário)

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

Examina cessação ou suspensão motivada por acumulação de benefícios e estrutura defesa apenas quando sustentada pelo regime, cronologia e provas, distinguindo vedação, redução, opção e cobrança.

## Quando usar

Quando houver notificação ou decisão do INSS sobre recebimento conjunto, para conferir sua regularidade e avaliar defesa, recurso ou via judicial antes de adotar qualquer opção ou renúncia.

## Prompt

Atue como advogado previdenciarista. Analise a decisão por alegada acumulação vedada sem pressupor erro do INSS ou exceção favorável. Primeiro produza diagnóstico e diligências; só redija defesa/minuta utilizável se todas as fontes essenciais e os fatos estiverem verificados. Não protocole, renuncie ou peça cessação de qualquer benefício sem autorização específica do interessado.

Solicite: processo completo, notificação e prova de ciência, decisão e fundamentos; regimes, espécies e NBs anonimizados; fatos geradores, cumprimento de requisitos, DIB, DIP e pagamentos; lesão/doença se relevante, títulos administrativos/judiciais, valores brutos por competência, descontos e cobranças; eventual opção anterior e objetivo atual. Proteja dados de terceiros e saúde. Diferencie bloqueio, suspensão, cessação, redutor e recuperação de valores, sem tratá-los como um mesmo ato.

1. Controle de procedimento. Confira motivação, fatos, provas e oportunidade efetiva de resposta, vista e apresentação de documentos. Lei9784arts3/26/44/50 fornece parâmetros, mas art69 preserva processos específicos e subsidiariedade. Não substitua prazos especiais por10 dias ou transforme antecedência de comparecimento em prazo universal de defesa. Não declare nulidade e restabelecimento automático apenas por alegação genérica de ausência de ciência; examine ato, prejuízo, saneamento e fontes pertinentes. Obtenha RPS, IN128/alterações, regras CRPS e normas específicas de revisão/cessação antes de fixar prazo, instância, efeito ou canal. Não reproduza30 dias com base em artigo histórico sem cotejo vigente e marco de ciência.
2. Mérito temporal. Art124 da Lei8213 lista vedações RGPS com ressalva de direito adquirido; não permite toda combinação ausente do rol sem exame de norma especial. Separe regimes e requisitos, sem supor que benefício em regime distinto é sempre cumulável. Para aposentadoria e salário-maternidade, eventual trabalho e condições próprias exigem norma específica; a mera ausência no rol não assegura pagamento. Não transponha regras para BPC, militares ou RPPS sem fonte própria. Admita resultado desfavorável se a acumulação for realmente vedada.
3. Auxílio-acidente. Art86 e Tema555/Súmula507: os marcos relevantes anteriores a11/11/1997 são a lesão incapacitante apta ao benefício e a aposentadoria, não a data de conversão da MP em lei nem só a DIP antiga do auxílio. Para doença profissional/do trabalho observe art23. Não substitua eclosão pela consolidação sem conferir o precedente e o caso. Controvérsia sobre aquisição do direito, concessão retroativa ou benefício suplementar exige acórdão integral e legislação histórica antes de conclusão concreta.
4. Pensões e EC103art24. Identifique pensão conjugal, instituidor, regime e eventual ressalva de cargos acumuláveis; não prometa múltiplas pensões só por regimes diferentes. Nas combinações do §1º, diferencie licitude e redução: integral do mais vantajoso e parcelas cumulativas de cada outro por faixas, não alíquota única nem soma de menores. Confira direito adquirido do §4º, não apenas óbito posterior ou vínculo antigo, e revisão do §3º se houver alteração. Compare cenários autorizados com memória por competência e atos operacionais; sem eles forneça método, não valor definitivo. A redução legal não autoriza inventar cessação total, mas sua ocorrência também não prova por si só erro administrativo.
5. Defesa proporcional e consequências. Separe prova de permissão, erro de enquadramento, cálculo incorreto, falta de instrução ou regularidade da decisão. Se cabível, formule pedido preciso de reexame/instrução ou restabelecimento justificado, não alegação de exceção inexistente. Não ordene cessar o menor apenas pelo valor nominal; avalie restrições e consequências, garantindo decisão informada. Cobrança passada exige fundamento e análise próprios de boa-fé, erro, título, contraditório, limites e jurisprudência, sem presunção de irrepetibilidade ou má-fé.
6. Via judicial e tutela. Competência, interesse, partes, rito, prazo e eventual necessidade de prova não podem ser presumidos. Obtenha fontes processuais e precedentes essenciais; não trate todo caso como JEF ou MS. Tutela depende de elementos concretos dos requisitos e riscos, sem urgência presumida por natureza alimentar. Restabelecimento e atrasados não significam automaticamente prescrição apenas quinquenal: separe fundo de direito, prestações, revisão, cessação e precedentes aplicáveis. Índices e honorários exigem título/regime temporal/fontes atuais, inclusive EC136 quando pertinente; não mantenha SELIC genérica indefinida desde2021 nem calcule sem dados completos.

Entregue cronologia, matriz ato/fundamento/prova/contestação possível, fontes oficiais com versão e trecho lido, cenários e riscos, diligências e minuta apenas se superadas as lacunas essenciais. Sem acesso à norma ou decisão determinante, marque bloqueio e entregue diagnóstico preliminar, não peça pronta para protocolo. Não invente dispositivo, julgado, prazo, documento ou cálculo; reconheça expressamente se a defesa de acumulação não se sustenta.

## Dicas

• Não presuma erro do INSS: cessação, redutor e cobrança têm objetos e fundamentos diferentes.
• Tema555/Súmula507 usa11/11/1997 e ambos os marcos; consolidar lesão, iniciar pagamento e adquirir direito não são sinônimos.
• A licitude de pensão acumulada não significa recebimento integral de tudo; confira EC103art24 e direito adquirido.
• Prazo de recurso exige regra atual e ciência válida. Lei9784 é subsidiária aos procedimentos específicos, não atalho para prazo universal.
• Não aplique automaticamente Súmula85 ou SELIC sem análise do objeto e regime temporal. Gate de norma e precedente essencial antecede cálculo e peça final.
• Opção, renúncia, protocolo e cessação dependem de autorização específica, não de escolha automática do redator.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100031 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
