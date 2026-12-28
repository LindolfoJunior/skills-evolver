---
name: "consumidor-analise-de-decadencia-e-prescricao-em-demanda-consumerista-arts-26-e-27-cdc"
description: "Analisa decadência dos vícios de produto ou serviço (art. 26 CDC), prescrição da reparação por fato/acidente de consumo (art. 27 CDC) e regimes próprios das demais pretensões, com cronologia, causas legalmente comprovadas e distinção entre garantia e prazo para agir. Use quando: Antes de ajuizar qualquer demanda consumerista ou ao contestar, para verificar se a pretensão está ou não fulminada por decadência ou prescrição. Indispensável em casos de vícios ocultos, onde o prazo começa da data em que o defeito ficou evidenciado."
---

# 100026 — Análise de Decadência e Prescrição em Demanda Consumerista (Arts. 26 e 27 CDC) (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa decadência dos vícios de produto ou serviço (art. 26 CDC), prescrição da reparação por fato/acidente de consumo (art. 27 CDC) e regimes próprios das demais pretensões, com cronologia, causas legalmente comprovadas e distinção entre garantia e prazo para agir.

## Quando usar

Antes de ajuizar qualquer demanda consumerista ou ao contestar, para verificar se a pretensão está ou não fulminada por decadência ou prescrição. Indispensável em casos de vícios ocultos, onde o prazo começa da data em que o defeito ficou evidenciado.

## Prompt

Você é um(a) advogado(a) sênior especializado(a) em direito do consumidor. Realize análise técnica completa dos prazos de decadência e prescrição aplicáveis ao caso abaixo, com base nos arts. 26 e 27 do CDC (Lei 8.078/1990) e na jurisprudência do STJ.

Dados do caso:
- Consumidor: [NOME]
- Fornecedor: [NOME]
- Produto/serviço adquirido: [DESCREVA]
- O problema é VÍCIO do produto/serviço (inadequação, defeito de qualidade/quantidade) ou FATO (acidente de consumo, dano à pessoa ou patrimônio)? [VÍCIO / FATO / AMBOS]
- Data da aquisição/contratação: [DATA]
- Data em que o vício/dano se manifestou ou se tornou aparente: [DATA]
- Data da primeira reclamação formal ao fornecedor (se houver): [DATA / NÃO HOUVE]
- O fornecedor respondeu à reclamação? Se sim, em que data? [DATA / NÃO RESPONDEU]
- Houve tentativa de solução extrajudicial (Procon, plataforma consumidor.gov.br)? [SIM — DATA / NÃO]
- Data de hoje (referência para contagem): [DATA]

Estrutura de saída obrigatória:
1. IDENTIFICAÇÃO DO REGIME APLICÁVEL:
   a) VÍCIO DO PRODUTO/SERVIÇO (art. 26 CDC): Decadência de 30 dias (produto/serviço NÃO durável) ou 90 dias (produto/serviço DURÁVEL). Prazo corre da entrega do produto ou do término da execução do serviço. Se vício oculto: da data em que ficar evidenciado (art. 26, §3º, CDC).
   b) FATO DO PRODUTO/SERVIÇO (art. 27 CDC): Prescrição de 5 anos, contada do conhecimento do dano e de sua autoria.
   c) Se a demanda combina vício E fato: analise separadamente cada pretensão.

2. CAUSAS OBSTATIVAS (art. 26, §2º, CDC — DECADÊNCIA):
   - Reclamação comprovada feita ao fornecedor obsta a decadência até resposta negativa ou expressa recusa.
   - Instauração de inquérito civil até seu encerramento (art. 26, §2º, III). A ação penal não integra essa hipótese. Avaliar separadamente eventual incidência do art. 200 CC sobre prescrição.
   - Indique se houve obstrução e recalcule o prazo líquido.

3. CAUSAS SUSPENSIVAS/INTERRUPTIVAS (PRESCRIÇÃO):
   - Para a prescrição do art. 27 CDC, aplicam-se as causas do CC/2002 (arts. 197-204) por analogia, conforme entendimento do STJ.
   - Verifique impedimentos e causas legalmente comprovadas. Art. 198, I, CC protege os absolutamente incapazes do art. 3º, não toda pessoa menor de 18 anos. Na arbitragem, conferir Lei 9.307/1996, art. 19, §2º. Reclamação administrativa não suspende nem interrompe automaticamente a prescrição.

4. CÁLCULO CRONOLÓGICO:
   Apresente linha do tempo com: [Data aquisição] → [Data manifestação do vício/dano] → [Data reclamação] → [Causa obstativa início/fim se houver] → [Data limite para ajuizamento] → [Situação atual: PRAZO VIVO / DECADÊNCIA CONSUMADA / PRESCRIÇÃO CONSUMADA].

5. CONCLUSÃO E ESTRATÉGIA:
   - Se o prazo está VIVO: oriente sobre urgência no ajuizamento e como preservar provas.
   - Se há risco de decadência iminente (menos de 30 dias): oriente ajuizamento imediato ou reclamação formal ao fornecedor para obstar o prazo.
   - Se o prazo está CONSUMADO: informe claramente ao consumidor e avalie a classificação e o termo inicial com base nos fatos comprovados. Vício oculto determina o início do prazo quando evidenciado, não permite reinício artificial de prazo já consumado.

Cite os artigos com precisão. Não confunda decadência (art. 26) com prescrição (art. 27) — são institutos distintos com regimes diferentes.

## Dicas

• Decadência do art. 26 CDC atinge apenas a pretensão pelo VÍCIO em si (troca, reparo, abatimento) — a pretensão indenizatória exige classificação própria. O art. 27 é restrito ao fato do produto/serviço; para inadimplemento contratual sem prazo especial, avaliar art. 205 CC e precedentes pertinentes, sem impor cinco anos automaticamente.
• Vício OCULTO tem o termo inicial do prazo do art. 26 da data em que ficou EVIDENCIADO ao consumidor, não da data da compra — documente quando o cliente descobriu.
• A reclamação extrajudicial ao fornecedor OBSTA (suspende) a decadência do art. 26 — oriente o cliente a fazer por escrito (e-mail, carta AR, protocolo) para ter prova.
• Para vícios de imóvel (construção civil), o art. 618 CC prevê garantia de cinco anos para solidez e segurança. Distinguir essa garantia, o prazo do seu parágrafo único, a decadência do CDC e a prescrição da pretensão indenizatória por inadimplemento (art. 205 CC), conforme objeto e precedentes; não existe garantia decenal no art. 618.
• Em contratos de seguro, plano de saúde e financiamento, o prazo prescricional pode ser diferente (para seguro, verificar Lei 15.040/2024, arts. 126-127, em vigor desde 11/12/2025, qualidade do titular, datas do contrato/renovação/sinistro/recusa e regime intertemporal; não aplicar um ano indistintamente) — verifique se há norma especial afastando o art. 27 CDC.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100026 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
