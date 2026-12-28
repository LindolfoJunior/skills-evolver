---
name: "trabalhista-analise-de-laudo-de-periculosidade"
description: "Revisa laudo de periculosidade, atividade e área de risco, habitualidade, exclusões, respostas e base de cálculo, incluindo alterações regulatórias e contratos anteriores. Use quando: Ao receber laudo de periculosidade ou esclarecimentos, para avaliar enquadramento específico, prova da exposição/eliminação do risco e temporalidade. Uso de arma, moto ou instalação elétrica isoladamente não decide o direito."
---

# 42 — Análise de Laudo de Periculosidade (Trabalhista)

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

Revisa laudo de periculosidade, atividade e área de risco, habitualidade, exclusões, respostas e base de cálculo, incluindo alterações regulatórias e contratos anteriores.

## Quando usar

Ao receber laudo de periculosidade ou esclarecimentos, para avaliar enquadramento específico, prova da exposição/eliminação do risco e temporalidade. Uso de arma, moto ou instalação elétrica isoladamente não decide o direito.

## Prompt

Não invente medições, documentos, fatos, precedentes ou conclusões periciais. Registre fontes oficiais, vigência e data da consulta, delimitando períodos e lacunas. A análise jurídica não substitui avaliação de médico do trabalho ou engenheiro de segurança.
Examine integralmente laudo, anexos e quesitos, posição processual, contrato e períodos de exposição.
1. Monte quadro de atividade, risco, área, frequência/duração, anexo, vigência, prova e conclusão. Não substituir conclusão técnica por inferência genérica.
2. Periculosidade: identifique atividade, área e anexo vigente da NR-16; risco genérico ou enquadramento na NR-10 isoladamente não basta. Anexo IV elétrico foi aprovado pela Portaria 1.078/2014, não 2012; examine hipóteses e exclusões, inclusive desenergização segura sem possibilidade de energização acidental. Art. 194 admite cessação com eliminação do risco: não rejeitar toda prova de EPC/EPI de forma automática, mas exigir demonstração técnica de eliminação, não mera entrega/redução.
Distinguir exposição permanente/intermitente de contato eventual fortuito ou habitual extremamente reduzido (Súmula 364), sem critério numérico universal. Para inflamáveis, diferencie operação, transporte, armazenamento, áreas, recipientes e exclusões legais, inclusive art. 193, § 5º; limite de transporte não é limite universal de armazenamento. Súmula 447 trata de permanência a bordo de aeronave durante abastecimento, não é tese geral favorável a frentistas. Segurança pessoal/patrimonial exige enquadramento legal/regulamentar, não simples porte/acesso a arma; confira transição da Lei 7.102/1983 revogada pela Lei 14.967/2024 e normas aplicáveis ao período.
Motocicletas: § 4º do art. 193 veio da Lei 12.997/2014, não 2013. Não usar Portaria 1.565/2014 como regra vigente incontroversa, pois foi anulada judicialmente; examine efeitos temporais/subjetivos no caso. O novo Anexo V da Portaria MTE 2.021/2025 entrou em vigor em 03/04/2026: verificar vias abertas, veículo abrangido e exclusões, como deslocamento exclusivamente casa-trabalho, circulação nas hipóteses internas/locais e uso eventual ou extremamente reduzido, além do laudo. Não retroagir novo anexo nem garantir direito a todo uso profissional de moto. Para agentes de trânsito e outras categorias, verificar anexo específico e vigência, sem lista fechada antiga.
3. Cálculos: insalubridade de 10%, 20% ou 40% conforme enquadramento, não conforme livre escolha. Observe art. 192, SV 4/STF e suspensão da Súmula 228 na parte que substituía base por salário básico: não trocar judicialmente o mínimo por salário-base ou normativo sem fundamento específico em lei/norma coletiva aplicável. Piso profissional por si não cria automaticamente nova base. Periculosidade em regra 30% do salário básico; para eletricitário contratado sob Lei 7.369/1985, confira Súmula 191, II/III e preservação da base salarial própria, sem tratá-lo como contrato novo posterior à Lei 12.740/2012. Não citar OJ 279 cancelada como vigente. Regime legal não permite pagamento cumulativo dos dois adicionais; admite-se formular pedidos alternativos e apurar opção, sem afirmar proibição de pleitear ambos. Cláusula coletiva alegada exige texto, validade, vigência e jurisprudência específica, não exceção presumida. Individualize reflexos cabíveis, parcelas já pagas e base de horas extras; não duplicar repousos já remunerados pelo adicional mensal nem pedir reflexos genéricos de DSR.
4. Prova e procedimento: regra do art. 195 exige perícia por profissional habilitado; em impossibilidade, como local desativado, examinar outros meios admitidos e contraditório (OJ 278 e Tema 231/TST para insalubridade), sem fingir inspeção. Diferencie prova empresarial e judicial. Liste quesitos não respondidos por número, falhas metodológicas e pedidos objetivos de esclarecimento. CPC 477, § 1º trata da manifestação das partes em quinze dias; § 2º trata dos esclarecimentos do perito. Verifique aplicação subsidiária, intimação, despacho e contagem trabalhista, sem anunciar prazo automático independente do processo. Arts. 479/480 permitem apreciação fundamentada e nova perícia se matéria insuficientemente esclarecida, não por mera discordância. Distinguir quesitos dirigidos ao perito de parecer do assistente técnico.
5. Entregue parecer equilibrado com inconsistências e limitações, tabela de quesitos respondidos/pendentes, minuta de manifestação ou esclarecimentos e pedido de nova perícia somente justificado. Para eletricidade, não limitar OJ 324 por corte abstrato sem examinar situação fática e direito intertemporal; NR-10 não gera adicional por si. Reavalie norma coletiva sem presumir que pode excluir direito legal de segurança. Demonstre cálculos por competência, sem honorários, reflexos ou indenizações automáticos.

## Dicas

Súmula 447 é de aeronave, não regra geral para frentistas. NR-10 ou arma isolada não bastam. Eliminação técnica do risco é juridicamente relevante pelo art. 194. Base do eletricitário antigo demanda Súmula 191, II/III. Moto: Lei 12.997/2014, portaria antiga anulada e novo Anexo V vigente em 03/04/2026; verificar exclusões e recorte temporal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 42 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
