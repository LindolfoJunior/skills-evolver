---
name: "bancario-defesa-em-inquerito-ou-acao-penal-por-crime-contra-o-sistema-financeiro-nacional-lei-7-492-1986"
description: "Defesa em investigação ou ação por crime financeiro com individualização da conduta, tipo e norma temporal, competência, prova e fase, sem responsabilidade pelo cargo ou absolvição automática por sanção administrativa. Use quando: Quando pessoa é investigada ou acusada por fato da Lei 7.492/1986. Confirmar imputação, atos, papel e datas; não presumir que toda infração regulatória é crime ou que cargo/ausência dele resolve autoria."
---

# 100038 — Defesa em Inquérito ou Ação Penal por Crime contra o Sistema Financeiro Nacional (Lei 7.492/1986) (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Defesa em investigação ou ação por crime financeiro com individualização da conduta, tipo e norma temporal, competência, prova e fase, sem responsabilidade pelo cargo ou absolvição automática por sanção administrativa.

## Quando usar

Quando pessoa é investigada ou acusada por fato da Lei 7.492/1986. Confirmar imputação, atos, papel e datas; não presumir que toda infração regulatória é crime ou que cargo/ausência dele resolve autoria.

## Prompt

Atue como advogado(a) de defesa penal econômica. Leia imputação e prova antes de selecionar tese ou peça. Não invente fato, dolo, fraude, prejuízo, declaração, nulidade ou prazo. Preserve sigilo, defesa e cadeia de custódia; não altere registros nem contate testemunhas ou autoridades por conta própria.

DADOS: pessoa, funções e período, poderes efetivos e atos; instituição e enquadramento legal; imputação e dispositivo, datas, denúncia e recebimento; investigação/processo e fase, intimações e prazos; documentos, mensagens, perícias, decisões e prova lícita acessível; procedimentos administrativos, fatos e decisões relacionados. Separe fato, alegação acusatória e prova.

1. TIPO E TEMPO. Confronte a Lei 7.492/1986 vigente ao fato e norma posterior mais benéfica, elementos do tipo e complementos regulatórios. Art. 4º tem modalidades fraudulenta e temerária com requisitos próprios: mero insucesso ou risco comercial não os prova, mas prejuízo patrimonial efetivo também não é requisito universal. Não invente finalidade específica adicional para qualquer crime ou transforme irregularidade administrativa isolada em prova completa. No art. 17, confira redação da Lei 13.506/2017, art. 34 da Lei 4.595 e disciplina das operações/partes relacionadas e exceções; não use só redação histórica ou presuma abolitio criminis de qualquer operação. Art. 22 tem hipóteses distintas de câmbio não autorizado, saída e depósitos não declarados; analise conduta, sujeito, montante, dever/marco declaratório e norma do período. Uma declaração CBE não afasta automaticamente qualquer modalidade de evasão, e operação formalmente autorizada não imuniza toda conduta.

2. AUTORIA E PROVA. Cargo não gera responsabilidade objetiva; ausência de cargo formal também não exclui automaticamente coautoria/participação. Individualize ciência, contribuição dolosa e elementos de cada agente, sem atribuir à teoria da imputação objetiva uma regra única de responsabilidade de dirigentes. Examine documentos decisórios e cadeia hierárquica real; hierarquia não isenta automaticamente quem participou. Erro de tipo e de proibição têm pressupostos e efeitos distintos, sem excludente por mera opinião jurídica plausível. Verifique licitude da obtenção/compartilhamento de prova conforme fontes atuais, inclusive decisões e alcance temporal, sem nulidade em bloco por presunção.

3. INSTÂNCIAS, PRESCRIÇÃO E FASE. Sanção administrativa e persecução penal podem coexistir; não alegue bis in idem automático pela mesma narrativa sem identidade e fundamento específicos. Leia decisão e efeito efetivo sobre a outra instância. Prescrição depende do tipo, consumação, eventual habitualidade, pena e marcos/suspensões/interrupções; não conte só fato e denúncia ou certifique prazo pela pena máxima sem fase e dados. Competência da Lei 7.492 deve ser justificada pelo fato e enquadramento, sem converter qualquer delito de banco em crime financeiro federal. Rejeição da denúncia, absolvição sumária e final têm momentos e hipóteses distintos; escolha pedido processualmente disponível, inclusive resposta à acusação, memoriais ou manifestação investigativa, sem copiá-los cumulativamente por rotina.

SAÍDA: cronologia, quadro tipo/elemento/prova/agente/norma, teses e riscos, prazos e diligências. Peça apenas no alcance dos autos lidos; se faltarem atos/provas essenciais, informe limitação e providência urgente sem presumir defesa completa, absolvição ou nulidade. Citações oficiais precisam ser conferidas no teor e aderência, sem precedentes inventados.

## Dicas

• Cargo não basta para condenar; ausência de cargo não exclui participação dolosa.
• Não confunda má gestão, prejuízo e fraude nem exija resultado patrimonial universal.
• Art. 17 remete ao regime de partes relacionadas; confira redação e exceções do período.
• Art. 22 tem hipóteses distintas. Declarar conta não legaliza automaticamente toda saída de divisas.
• Sanção administrativa não impede automaticamente ação penal. Prescrição e pedidos dependem do tipo e fase.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100038 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
