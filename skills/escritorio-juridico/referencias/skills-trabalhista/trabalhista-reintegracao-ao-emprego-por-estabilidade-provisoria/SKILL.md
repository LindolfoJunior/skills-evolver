---
name: "trabalhista-reintegracao-ao-emprego-por-estabilidade-provisoria"
description: "Estrutura pedido de reintegração conforme a modalidade de garantia provisória, seus requisitos, provas e período de proteção, sem presumir nulidade da dispensa. Use quando: Quando houver elementos de estabilidade provisória e dispensa incompatível com essa proteção; avaliar prazo remanescente, tutela urgente e eventual indenização alternativa."
---

# 100001 — Reintegração ao Emprego por Estabilidade Provisória (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura pedido de reintegração conforme a modalidade de garantia provisória, seus requisitos, provas e período de proteção, sem presumir nulidade da dispensa.

## Quando usar

Quando houver elementos de estabilidade provisória e dispensa incompatível com essa proteção; avaliar prazo remanescente, tutela urgente e eventual indenização alternativa.

## Prompt

Atue como advogado trabalhista. Elabore minuta de reintegração a partir dos fatos e documentos fornecidos, sem inventar requisitos ou precedentes.
1. Monte cronologia de admissão, dispensa, aviso, evento protetivo e término da garantia. Identifique contrato, categoria, normas coletivas, motivo da ruptura e defesas possíveis. Analise prescrição bienal e quinquenal conforme datas reais.
2. Determine a modalidade: gestante (ADCT art.10,II,b; CLT391-A; Súmula244/TST), acidente/doença ocupacional (Lei8.213 art.118; Súmula378/TST e Tema125/TST), CIPA (ADCT10,II,a e Súmula339), dirigente sindical (CLT543 e Súmula369) ou outra com norma própria. Não transplante requisitos de uma modalidade a outra. Na gravidez, diferencie o desconhecimento patronal (244,I) do contrato a termo (244,III), conferindo o regime contratual específico. Na doença ocupacional reconhecida após a ruptura, examine nexo causal ou concausal: Tema125 dispensa afastamento superior a15 dias e recebimento de benefício acidentário nessa hipótese; ausência de B91 não exclui automaticamente a proteção.
3. Verifique se a proteção realmente subsiste. Extinção do estabelecimento na hipótese da Súmula339,II não gera automaticamente indenização ao cipeiro; não equipare fechamento parcial, mudança societária ou alegação de reestruturação à extinção efetiva. Diferencie outros regimes.
4. Fundamente a tutela de urgência somente com probabilidade do direito, perigo concreto e reversibilidade (CPC300). Peça reintegração em condições compatíveis com o contrato e a aptidão médica, preservação dos direitos pertinentes e prazo/multa proporcionais. Não use a tutela como pressão econômica nem assegure deferimento.
5. Individualize salários do afastamento, parcelas contratuais, benefícios e recolhimentos cabíveis, evitando duplicidade com valores pagos. Se período encerrado ou reintegração juridicamente inviável, avalie indenização substitutiva e Súmula396, com período e base demonstrados; não a presuma em toda extinção empresarial. Não some multa rescisória incompatível com a restauração do vínculo.
6. Apresente pedidos certos, determinados e com indicação de valor (CLT840), memória de estimativa, documentos faltantes e riscos. Restrinja documentos médicos aos necessários e avalie sigilo. Confira vigência e inteiro teor das fontes antes do uso.
Marco temporal: a Lei15.371/2026 entra em vigor em01/01/2027 (art.14). Não aplique retroativamente sua nova proteção parental a fatos de2026; para fatos posteriores, examine seus requisitos e transição, sem confundi-la com proteção gestacional.

## Dicas

Organize prova do fato protetivo e datas, não apenas rótulos B31/B91. Na CIPA, confirme eleição, mandato e efetiva situação do estabelecimento. Não prometa reintegração nem conversão automática. Para doença ocupacional, avalie perícia e Tema125/TST. Preserve dados de saúde e declare lacunas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100001 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
