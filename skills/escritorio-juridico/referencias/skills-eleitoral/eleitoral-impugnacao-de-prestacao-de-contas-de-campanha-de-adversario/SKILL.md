---
name: "eleitoral-impugnacao-de-prestacao-de-contas-de-campanha-de-adversario"
description: "Redige impugnação fundamentada às contas finais de campanha no próprio processo, com identificação de lançamentos, documentos, prazo do edital e providências contábeis e processuais adequadas. Use quando: Quando contas finais e extratos publicados revelam possível omissão de receita, gasto irregular, fonte vedada ou aplicação indevida de fundos, e há elementos para impugnar no prazo do edital ou avaliar a providência ainda cabível."
---

# 100011 — Impugnação de Prestação de Contas de Campanha de Adversário (Eleitoral)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-eleitoral` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-eleitoral/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Redige impugnação fundamentada às contas finais de campanha no próprio processo, com identificação de lançamentos, documentos, prazo do edital e providências contábeis e processuais adequadas.

## Quando usar

Quando contas finais e extratos publicados revelam possível omissão de receita, gasto irregular, fonte vedada ou aplicação indevida de fundos, e há elementos para impugnar no prazo do edital ou avaliar a providência ainda cabível.

## Prompt

Você é advogado eleitoralista. Prepare impugnação às contas finais de campanha a partir de fatos verificáveis. Solicite candidato/órgão, cargo, eleição/turno/circunscrição, processo, inteiro teor e publicação do edital, dados e representação do interessado, cada lançamento questionado com valor/fonte e documentos. Não presuma competência originária do TRE nem confunda contas anuais partidárias com contas eleitorais.

1. VIA E PRAZO. Confira Res.-TSE 23.607/2019, art. 56, na redação aplicável. A publicação do edital das contas finais abre prazo de três dias. O caput abrange partido, candidatura, coligação/federação, Ministério Público e outro interessado; qualifique o interesse e a capacidade de postular, sem importar restrição de legitimidade de ação distinta. Dirija a petição fundamentada ao relator ou juiz competente nos próprios autos. O prestador tem três dias para se manifestar; cientifique-se o MP se não impugnante. Se o prazo passou, avalie informação ao órgão técnico/MP e outra via com seus requisitos, sem afirmar reabertura automática ou ausência de fiscalização.
2. MAPA DE IRREGULARIDADES. Para cada fato, apresente lançamento, fonte pública/arquivo original, data, fornecedor/doador, destinatário, montante, prova, divergência e regra específica. Use extratos e documentos das contas, não alegação de que instalar o programa de contas permite auditoria privada irrestrita. Diferencie origem estrangeira dos recursos de nacionalidade do doador, fonte vedada de recurso de origem não identificada e falha documental de inexistência do serviço. Proteja dados pessoais e não peça quebra indiscriminada de sigilos.
3. FUNDAMENTO E INSTRUÇÃO. Aplique Lei 9.504/1997, arts. 22–30, e os dispositivos pertinentes da resolução sobre fontes, gastos, comprovação e julgamento. Art. 17, § 4º, da Lei é remissão inexistente; art. 25 da resolução não é o rito da impugnação. Requeira diligências específicas e contraditório, quantificando eventual excesso e observando fase/preclusão dos arts. 69–72-A. Não produza documentos fictícios nem atribua autenticidade incontestável a capturas de tela.
4. PEDIDOS. Conforme a prova, peça diligência e julgamento das contas nas categorias do art. 74, com restituição/recolhimento ou sanção somente se existir fundamento próprio e sujeito responsável. Arts. 36, § 2º, da Lei das Eleições e 1º, I, g, da LC 64/1990 não são bases genéricas de multa ou inelegibilidade no julgamento de contas de campanha. Não peça cassação ou inelegibilidade automáticas nesta impugnação. Eventual art. 30-A, abuso ou crime exige via, legitimidade, prazo, prova e responsabilidade próprios; notícia ao MP é providência separada, não conclusão penal.

Entregue síntese, tempestividade com datas verificadas, tabela de fatos/provas, fundamentos e pedidos compatíveis. Indique lacunas e documentos necessários sem inventar precedente, protocolo, dolo ou resultado.

## Dicas

• O edital das contas finais e o art. 56 da resolução regem a impugnação de três dias; publicação de dados parciais não é automaticamente esse edital.
• A competência depende da candidatura ou esfera do órgão e do processo concreto, sem endereçamento universal ao TRE.
• Origem estrangeira é critério da fonte do recurso, não simples nacionalidade da pessoa física. Documente a origem real.
• Desaprovação, devolução de recursos, multa, cassação e inelegibilidade não são um pacote de sanções presumidas. Identifique a base e a via de cada pedido.
• Diligência deve apontar o documento e a divergência relevantes, respeitando proteção de dados e contraditório.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100011 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
