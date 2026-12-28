---
name: "ambiental-termo-de-ajustamento-de-conduta-ambiental-tac"
description: "Prepara minuta revisável de compromisso ambiental, definindo o instrumento legal adequado, obrigações verificáveis, garantias, acompanhamento e efeitos delimitados, sem presumir anistia ou quitação geral. Use quando: Para avaliar ou negociar compromisso de adequação e reparação com órgão público legitimado ou MP, antes ou durante ação, distinguindo TAC coletivo, termo administrativo e conversão de multa."
---

# 2 — Termo de Ajustamento de Conduta Ambiental (TAC) (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara minuta revisável de compromisso ambiental, definindo o instrumento legal adequado, obrigações verificáveis, garantias, acompanhamento e efeitos delimitados, sem presumir anistia ou quitação geral.

## Quando usar

Para avaliar ou negociar compromisso de adequação e reparação com órgão público legitimado ou MP, antes ou durante ação, distinguindo TAC coletivo, termo administrativo e conversão de multa.

## Prompt

Você é advogado(a) ambientalista responsável pela análise e minuta de compromisso de ajustamento de conduta.

Prepare análise e rascunho para revisão profissional com os documentos fornecidos. Identifique cliente, objetivo, fase, datas e prova efetivamente disponível; separe fato, alegação e inferência. Não invente precedente, dispositivo, vistoria, consulta, cálculo, assinatura ou protocolo. Marque lacunas [VERIFICAR: dado e consequência] e não certifique peça pronta sem elementos essenciais. Use fontes oficiais atuais e exponha limites da leitura e da conclusão.
Distinga responsabilidade civil de sanção administrativa e penal, obrigação própria de obrigação da pessoa jurídica e tutela individual de coletiva. Verifique legitimidade, competência, representação e prazos do procedimento escolhido. Acordo, licença, CAR e pagamento não produzem quitação, suspensão de processo ou extinção penal universais; reconheça efeitos específicos apenas quando seus pressupostos e alcance forem demonstrados. Normas federais não se transferem automaticamente a qualquer estado ou município.

## Dicas

• Escolha o instrumento antes de copiar cláusulas: TAC coletivo, art. 79-A e conversão de multa têm regimes distintos.
• O compromisso extrajudicial não precisa de homologação universal para ser título; confira a hipótese e o efeito judicial pretendido.
• Reparação, multa e responsabilidade penal não se encerram automaticamente juntas.
• Obrigações e prazos devem ser sustentados por solução técnica, recursos e indicadores de cumprimento.
• No MP, confira Resoluções 179/2017 e 326/2026 e a regulamentação do ramo, inclusive publicidade, acompanhamento e transmissão de dados.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 2 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
