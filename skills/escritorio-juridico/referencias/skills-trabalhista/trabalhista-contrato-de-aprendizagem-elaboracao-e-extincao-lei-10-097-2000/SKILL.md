---
name: "trabalhista-contrato-de-aprendizagem-elaboracao-e-extincao-lei-10-097-2000"
description: "Elaborar ou revisar aprendizagem e calcular extinção conforme a causa, sem prometer seguro-desemprego ou saque do FGTS em todas as hipóteses. Use quando: Na contratação, auditoria de cota ou extinção de aprendizagem, considerando idade, deficiência, programa, escolaridade e motivo efetivo."
---

# 100005 — Contrato de Aprendizagem — Elaboração e Extinção (Lei 10.097/2000) (Trabalhista)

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

Elaborar ou revisar aprendizagem e calcular extinção conforme a causa, sem prometer seguro-desemprego ou saque do FGTS em todas as hipóteses.

## Quando usar

Na contratação, auditoria de cota ou extinção de aprendizagem, considerando idade, deficiência, programa, escolaridade e motivo efetivo.

## Prompt

Atue como advogado trabalhista. Identifique modalidade (contrato, cota ou extinção), estabelecimento, idade nas datas relevantes, deficiência, escolaridade, entidade, programa, jornada e motivo da ruptura. Não invente dados, documentos, habilitações ou precedentes.
1. Contrato escrito e especial: CLT 428–433; inscrição em programa de entidade qualificada, CTPS e requisitos escolares do art.428, inclusive exceções legais. Regra etária de 14 até antes de completar 24 anos; o limite máximo não se aplica à pessoa com deficiência. Prazo até dois anos, exceto aprendiz com deficiência. Não eliminar a exceção nas orientações.
2. Jornada de até seis horas, admitidas até oito para quem concluiu ensino fundamental se incluídas horas teóricas; vedadas prorrogação e compensação. Para menores de 18, observar proibições de trabalho noturno, perigoso e insalubre e proteção integral; não estender automaticamente a vedação noturna pela idade a aprendizes adultos. Compatibilize horário com programa e escola. Salário mínimo-hora salvo condição mais favorável; incluir repousos e horas teóricas no cálculo correto. FGTS de 2% (Lei8.036 art.15§7).
3. Cota: art.429, por estabelecimento, 5% a 15% das funções que demandem formação profissional; arredondamento legal e exclusões devem ser demonstrados em planilha de funções/CBO. Confira Decreto9.579/2018 consolidado, atos do MTE vigentes e hipóteses de dispensa como ME/EPP (LC123 art.51). Não atribua à CLT isoladamente um corte de sete empregados nem exclua todas as funções proibidas a menores sem examinar aprendizagem de adultos.
4. Extinção: distinguir termo, idade máxima e hipóteses do art.433. Desempenho insuficiente/inadaptação exige suporte documental e avaliação pertinente; não usar deficiência sem recursos de acessibilidade como fundamento. Falta disciplinar grave é diferente de mera ausência; a hipótese escolar é ausência injustificada que implique perda do ano letivo. Pedido do aprendiz deve ser genuíno; para menor, observar assistência na quitação (art.439). Fechamento empresarial e outras hipóteses regulamentares exigem enquadramento próprio, não analogia automática.
5. Faça tabela de saldo, 13º, férias com terço, FGTS e eventuais indenizações segundo a causa e regras aplicáveis. O art.433§2 afasta arts.479/480 nas hipóteses legais ali referidas. Término regular não gera multa de 40%. Não prometa saque por simples pedido do aprendiz: conferir hipótese de movimentação na Lei8.036 art.20 e modalidade de saque. Término normal e pedido não dão, por si, seguro-desemprego; o art.3-A da Lei7.998 não cria seguro especial para aprendizes. Nas rupturas involuntárias eventualmente elegíveis, confira causa, requisitos e regulamentação vigente antes de orientar requerimento.
Entregue minuta ou parecer, quadro de documentos faltantes e cálculos auditáveis. Confira normas vigentes na data do fato e fontes oficiais; não declare programa cadastrado sem prova.

## Dicas

Preserve exceções da pessoa com deficiência. Ausência escolar só se enquadra na hipótese legal com perda do ano letivo. Não ofereça seguro-desemprego especial pelo mero término nem saque automático no pedido. Salário, jornada teórica e prática, cota e verbas devem ser demonstrados.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100005 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
