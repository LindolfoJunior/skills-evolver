---
name: "eleitoral-recurso-contra-rejeicao-de-contas-de-campanha-eleitoral"
description: "Prepara recurso contra julgamento de contas de campanha, identificando a decisão, a via recursal, a publicação relevante, a prova admissível e a diferença entre julgamento contábil, restituição e sanções próprias. Use quando: Após decisão judicial sobre contas de campanha, para avaliar recurso ao TRE, recurso interno contra decisão monocrática ou recurso especial ao TSE, conforme o órgão, a espécie de decisão e os fundamentos impugnados."
---

# 100012 — Recurso contra Rejeição de Contas de Campanha Eleitoral (Eleitoral)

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

Prepara recurso contra julgamento de contas de campanha, identificando a decisão, a via recursal, a publicação relevante, a prova admissível e a diferença entre julgamento contábil, restituição e sanções próprias.

## Quando usar

Após decisão judicial sobre contas de campanha, para avaliar recurso ao TRE, recurso interno contra decisão monocrática ou recurso especial ao TSE, conforme o órgão, a espécie de decisão e os fundamentos impugnados.

## Prompt

Você é advogado eleitoralista. Examine integralmente a decisão sobre contas de campanha e prepare o recurso realmente cabível. Solicite candidato/partido, cargo, pleito, processo, órgão e natureza monocrática/colegiada, inteiro teor, certidão da publicação/intimação, situação de eleito, calendário, procuração, relatório técnico, parecer do MP, diligências, documentos já juntados e datas. Não transforme toda decisão do TRE em recurso ordinário ao TSE.

1. ADMISSIBILIDADE. Confira Lei 9.504/1997, art. 30, §§ 5º–6º, Res.-TSE 23.607/2019, arts. 85–88, CF, art. 121, § 4º, e regimento quando a decisão for monocrática. Da decisão do juiz, recurso ao TRE em três dias; do acórdão regional, recurso especial ao TSE nas hipóteses constitucionais I/II, em três dias. Decisão individual pode exigir recurso interno próprio antes do especial. Art. 267 do CE não basta para criar a via e art. 276, II, não faz do processo de contas um recurso ordinário. Confirme forma, local e data da publicação, inclusive regras especiais dos eleitos, arts. 78/86, antes de calcular o prazo; não espere intimação pessoal inexistente. Examine contagem e eventual indisponibilidade oficialmente certificada conforme o regime temporal.
2. FUNDAMENTOS. Separe cada irregularidade, valor, percentual, fonte, conclusão técnica/judicial, prova tempestiva e erro de direito ou de apreciação. Demonstre a rastreabilidade real, e não só boa-fé abstrata. Distinga erro formal/material corrigido ou irrelevante de falha que comprometa a regularidade, nos arts. 74/76 e art. 30, §§ 2º–2º-A, da Lei. Proporcionalidade exige análise quantitativa e qualitativa, não aprovação automática abaixo de dez por cento. Fonte vedada, origem não identificada, fundo público e ausência de comprovação precisam tratamento específico.
3. CONTRADITÓRIO E PROVA. Verifique se foi dada oportunidade específica para a falha usada na decisão e eventual nulidade com prejuízo. Arts. 69, 72 e 72-A da resolução e o regime de documento novo não permitem juntar livremente em recurso o que precluiu. Depois do parecer conclusivo, ressalve a hipótese própria do art. 72 e a admissão restrita, nas instâncias ordinárias, para evitar enriquecimento sem causa do erário. Diferencie afastar/reduzir recolhimento de reformar o julgamento das contas. No recurso especial, delimite questão de direito, fatos fixados, prequestionamento e, se invocada, divergência demonstrada; não peça simples reexame do acervo nem invente acórdão paradigma.
4. PEDIDOS. Peça reforma para aprovação ou ressalvas se os requisitos estiverem demonstrados; subsidiariamente, anulação por vício processual específico ou revisão do montante/recolhimento/sanção com sua base própria. Aprovação com ressalvas está no art. 30, II, da Lei e art. 74, II, da resolução, não no art. 30, § 3º, desta. Não use art. 36, § 2º, da Lei como multa contábil universal. Ressalvas não impedem toda devolução ao Tesouro. Mera desaprovação das contas de campanha não gera por si só inelegibilidade da alínea g nem ausência de quitação; não prestação e decisões por ilícitos autônomos são diferentes. Eventual tutela recursal exige cabimento e requisitos concretos, sem efeito suspensivo ou liminar garantidos.

Entregue quadro de admissibilidade, fundamentos vinculados aos autos, pedidos e lista de pendências. Identifique precedente apenas após conferência em fonte oficial, sem criar números ou assegurar provimento.

## Dicas

• Identifique primeiro a espécie de decisão: juiz, decisão monocrática de relator e acórdão regional têm percursos distintos.
• Três dias não significam sempre contar da mesma forma de publicação. Confira especialmente contas de eleitos e indisponibilidade certificada.
• Documento tardio para evitar enriquecimento do erário não equivale a reabrir todo o julgamento contábil.
• Pequeno percentual e boa-fé não apagam falhas qualitativas graves; explicite prova e impacto na fiscalização.
• Corrija a premissa sobre inelegibilidade automática e distinga aprovação com ressalvas de dispensa de restituição.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100012 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
