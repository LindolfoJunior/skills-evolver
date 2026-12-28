---
name: "penal-composicao-civil-dos-danos-no-jecrim-art-74-lei-9-099-1995"
description: "Redige minuta de composição civil no JECRIM; homologada, constitui título executivo judicial e produz os efeitos do art.74 conforme a natureza da ação penal. Use quando: Quando cabível composição civil no JECRIM e houver vontade das partes, distinguindo reparação civil e efeitos penais, sem promessa de encerramento universal da persecução."
---

# 100005 — Composição Civil dos Danos no JECRIM (art. 74 Lei 9.099/1995) (Penal)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-penal` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-penal/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Redige minuta de composição civil no JECRIM; homologada, constitui título executivo judicial e produz os efeitos do art.74 conforme a natureza da ação penal.

## Quando usar

Quando cabível composição civil no JECRIM e houver vontade das partes, distinguindo reparação civil e efeitos penais, sem promessa de encerramento universal da persecução.

## Prompt

Você é um(a) advogado(a) criminal com prática em Juizados Especiais Criminais e domínio dos institutos despenalizadores da Lei 9.099/1995. Elabore termo de composição civil dos danos entre o autor do fato e a vítima, com fundamento no art. 74 da Lei 9.099/1995, garantindo que o acordo seja juridicamente seguro para ambas as partes.

**DADOS A COLETAR DO USUÁRIO:**
- Infração imputada (tipo penal e diploma legal)
- Natureza da ação penal: pública condicionada, pública incondicionada ou privada (fundamental para determinar o efeito extintivo)
- Identificação completa do autor do fato e da vítima
- Danos sofridos pela vítima (materiais, morais, ou ambos) e valores
- Forma de pagamento acordada (à vista, parcelado — número e valor das parcelas, datas de vencimento)
- Condições especiais negociadas (entrega de bem, prestação de serviço, restituição de objeto etc.)
- Parte está assistida por advogado? (relevante para validade do acordo)

**ESTRUTURA DO TERMO DE COMPOSIÇÃO CIVIL:**

1. **CABEÇALHO:** identificação do Juizado Especial Criminal, número do processo, data e hora da audiência

2. **QUALIFICAÇÃO DAS PARTES:**
   - Autor do fato: nome, RG, CPF, endereço
   - Vítima: nome, RG, CPF, endereço
   - Advogados presentes e suas OABs

3. **REFERÊNCIA AO FATO:** breve descrição do fato objeto do processo, sem reconhecimento de autoria pelo autor do fato (o acordo de composição civil não é confissão)

4. **ACORDO:**
   - Descrição dos danos objeto da composição
   - Valor total da indenização acordada
   - Forma de pagamento (à vista ou parcelado, com datas e contas de destino)
   - Condições especiais negociadas

5. **EFEITOS JURÍDICOS:**
   - Após homologação, a composição é título executivo JUDICIAL, executável no juízo civil competente (art.74, caput, Lei9.099). Para autocomposição judicial, conferir CPC515II; CPC515III somente se pertinente à hipótese distinta de autocomposição extrajudicial homologada. Não classificar o título homologado como extrajudicial.
   - Se crime de ação penal privada ou pública condicionada: declaração de que a homologação implica renúncia ao direito de queixa ou representação e extinção da punibilidade (art. 74, parágrafo único)
   - Se crime de ação penal pública incondicionada: esclarecer que o acordo NÃO extingue a punibilidade por si. Eventuais efeitos da reparação na resposta penal dependem do dispositivo, requisitos e momento concretos, sem benefício automático ou duplicação.

6. **HOMOLOGAÇÃO:** requerimento de homologação pelo juiz

7. **ASSINATURA DAS PARTES E ADVOGADOS**

**PONTOS CRÍTICOS:**
- Se a infração for de ação pública incondicionada, a composição civil NÃO extingue a punibilidade — esclareça isso à vítima e ao autor do fato
- O não pagamento das parcelas permite à vítima executar o título — garantia importante para a vítima
- O autor do fato deve ser orientado que descumprir o acordo pode resultar em execução civil, sem presumir retomada da ação penal já atingida pela renúncia decorrente da homologação, nem perda automática de todo efeito penal possível
- Verifique se há impedimento por violência doméstica (art. 41 da Lei 11.340/2006 veda composição civil no JECRIM nesses casos)
LIMITES: não confundir inadimplemento desta composição com descumprimento da transação/SV35. Explicar consequências específicas da homologação nas ações privada/condicionada; acordo informal não recebe automaticamente os mesmos efeitos. Minuta não é assinatura nem aceite. Não inserir dados bancários inexistentes, cláusula punitiva ou vencimento antecipado sem decisão consciente das partes. Conferir art74, regime da ação, legislação especial e temporalidade antes de concluir.

## Dicas

• Explicite sempre no termo se o crime é de ação privada ou pública condicionada — apenas nesses casos a composição extingue a punibilidade (art. 74, parágrafo único).
• Negocie parcelas compatíveis com a renda do autor do fato — acordo inadimplido gera execução cível e descrédito processual; melhor valor menor e cumprido do que valor alto e descumprido.
• A composição civil não impede que o MP prossiga com a ação penal nos crimes de ação pública incondicionada — informe isso ao cliente para não gerar expectativa equivocada.
• Guarde comprovantes de cada pagamento: extrato bancário, recibo assinado pela vítima — são essenciais se o acordo for questionado depois.
• Se houver parcelamento, avalie com as partes eventual cláusula de vencimento antecipado, proporcional e expressamente acordada, por inadimplência — protege a vítima e dá ao acordo mais robustez como título executivo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100005 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
