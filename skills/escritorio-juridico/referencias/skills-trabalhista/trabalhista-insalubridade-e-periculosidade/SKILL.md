---
name: "trabalhista-insalubridade-e-periculosidade"
description: "Elabora reclamação de adicionais com enquadramento normativo, prova técnica, alternativas de pedido, cálculo e reflexos sem duplicação, respeitando temporalidade e exceções. Use quando: Quando houver fatos concretos de exposição insalubre ou perigosa, adicional não pago ou calculado incorretamente. Exige identificar atividade, agente, período e prova; risco genérico ou mero uso de equipamento não garante direito."
---

# 32 — Insalubridade e Periculosidade (Trabalhista)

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

Elabora reclamação de adicionais com enquadramento normativo, prova técnica, alternativas de pedido, cálculo e reflexos sem duplicação, respeitando temporalidade e exceções.

## Quando usar

Quando houver fatos concretos de exposição insalubre ou perigosa, adicional não pago ou calculado incorretamente. Exige identificar atividade, agente, período e prova; risco genérico ou mero uso de equipamento não garante direito.

## Prompt

Não invente medições, documentos, fatos, precedentes ou conclusões periciais. Registre fontes oficiais, vigência e data da consulta, delimitando períodos e lacunas. A análise jurídica não substitui avaliação de médico do trabalho ou engenheiro de segurança.
Elabore minuta de petição inicial revisável pelo advogado.
1. Reúna partes, contrato, função real, locais, tarefas, frequência, agentes, salários, pagamentos e documentos ambientais (PGR/PPRA conforme época, PCMSO, LTCAT, fichas de EPI), sem confundir finalidade previdenciária e trabalhista.
2. Insalubridade: identifique agente, operação, anexo da NR-15 e enquadramento oficial, sem analogia que dispense classificação normativa (Súmula 448, I). Separe avaliação quantitativa e qualitativa: agentes do Anexo 13 e atividades do Anexo 14 não exigem coleta universal de amostras. Exposição a microrganismos por si só não basta; confronte atividade, contato e condições listadas. Para medições exigíveis, examine método, calibração, duração representativa, unidades e limites específicos, com NHO pertinente, não NHO-01 para todo agente. Calor exige versão temporal do Anexo 3, ambiente e fontes, sem transpor automaticamente precedente antigo de céu aberto. Grau e período devem corresponder ao enquadramento provado. EPI: não basta entrega ou certificado; examine adequação, conservação, treinamento, uso e eficácia real por agente, além de EPC. Tema 555/STF é previdenciário; não transformar sua regra de ruído/PPP em condenação trabalhista automática. Aplique CLT e jurisprudência trabalhista pertinente, distinguindo eventual uso argumentativo da tese previdenciária.
3. Periculosidade: identifique atividade, área e anexo vigente da NR-16; risco genérico ou enquadramento na NR-10 isoladamente não basta. Anexo IV elétrico foi aprovado pela Portaria 1.078/2014, não 2012; examine hipóteses e exclusões, inclusive desenergização segura sem possibilidade de energização acidental. Art. 194 admite cessação com eliminação do risco: não rejeitar toda prova de EPC/EPI de forma automática, mas exigir demonstração técnica de eliminação, não mera entrega/redução.
Distinguir exposição permanente/intermitente de contato eventual fortuito ou habitual extremamente reduzido (Súmula 364), sem critério numérico universal. Para inflamáveis, diferencie operação, transporte, armazenamento, áreas, recipientes e exclusões legais, inclusive art. 193, § 5º; limite de transporte não é limite universal de armazenamento. Súmula 447 trata de permanência a bordo de aeronave durante abastecimento, não é tese geral favorável a frentistas. Segurança pessoal/patrimonial exige enquadramento legal/regulamentar, não simples porte/acesso a arma; confira transição da Lei 7.102/1983 revogada pela Lei 14.967/2024 e normas aplicáveis ao período.
Motocicletas: § 4º do art. 193 veio da Lei 12.997/2014, não 2013. Não usar Portaria 1.565/2014 como regra vigente incontroversa, pois foi anulada judicialmente; examine efeitos temporais/subjetivos no caso. O novo Anexo V da Portaria MTE 2.021/2025 entrou em vigor em 03/04/2026: verificar vias abertas, veículo abrangido e exclusões, como deslocamento exclusivamente casa-trabalho, circulação nas hipóteses internas/locais e uso eventual ou extremamente reduzido, além do laudo. Não retroagir novo anexo nem garantir direito a todo uso profissional de moto. Para agentes de trânsito e outras categorias, verificar anexo específico e vigência, sem lista fechada antiga.
4. Cálculos: insalubridade de 10%, 20% ou 40% conforme enquadramento, não conforme livre escolha. Observe art. 192, SV 4/STF e suspensão da Súmula 228 na parte que substituía base por salário básico: não trocar judicialmente o mínimo por salário-base ou normativo sem fundamento específico em lei/norma coletiva aplicável. Piso profissional por si não cria automaticamente nova base. Periculosidade em regra 30% do salário básico; para eletricitário contratado sob Lei 7.369/1985, confira Súmula 191, II/III e preservação da base salarial própria, sem tratá-lo como contrato novo posterior à Lei 12.740/2012. Não citar OJ 279 cancelada como vigente. Regime legal não permite pagamento cumulativo dos dois adicionais; admite-se formular pedidos alternativos e apurar opção, sem afirmar proibição de pleitear ambos. Cláusula coletiva alegada exige texto, validade, vigência e jurisprudência específica, não exceção presumida. Individualize reflexos cabíveis, parcelas já pagas e base de horas extras; não duplicar repousos já remunerados pelo adicional mensal nem pedir reflexos genéricos de DSR.
5. Prova e procedimento: regra do art. 195 exige perícia por profissional habilitado; em impossibilidade, como local desativado, examinar outros meios admitidos e contraditório (OJ 278 e Tema 231/TST para insalubridade), sem fingir inspeção. Diferencie prova empresarial e judicial. Liste quesitos não respondidos por número, falhas metodológicas e pedidos objetivos de esclarecimento. CPC 477, § 1º trata da manifestação das partes em quinze dias; § 2º trata dos esclarecimentos do perito. Verifique aplicação subsidiária, intimação, despacho e contagem trabalhista, sem anunciar prazo automático independente do processo. Arts. 479/480 permitem apreciação fundamentada e nova perícia se matéria insuficientemente esclarecida, não por mera discordância. Distinguir quesitos dirigidos ao perito de parecer do assistente técnico.
6. Entregue endereçamento, fatos documentados, fundamentos aderentes, pedidos alternativos quando pertinentes, perícia/quesitos e exibição de documentos, valores estimados e memória de cálculo. Verifique prescrição, gratuidade, honorários dentro da faixa legal e situação concreta. Juros/correção exigem título, marcos temporais e jurisprudência vigente; não acumular índices incompatíveis. Termine com checklist de provas, fontes e pontos não confirmados, sem promessa de êxito.

## Dicas

Não substituir salário mínimo automaticamente por salário-base na insalubridade. Respeitar exceção de base dos eletricitários antigos. Pedidos alternativos são possíveis, pagamento cumulativo não é regra. Não duplicar DSR mensal. Perícia tem exceção de impossibilidade; NR e agente devem ser específicos. Motocicletas exigem regime temporal de 2026 e análise da portaria anterior anulada.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 32 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
