---
name: "previdenciario-acao-de-concessao-de-aposentadoria-especial"
description: "Analisa aposentadoria especial do RGPS e reconhecimento de períodos especiais com prova técnica e normas temporais, direito adquirido, transição/idade, EPI e conversão permitida de especial em comum. Use quando: Quando há exposição nociva e pretensão de aposentadoria especial ou cômputo permitido de períodos. Examine agente, atividade, período, documentação técnica, marcos da reforma e requisitos, sem enquadramento automático por cargo ou quinze/vinte/vinte e cinco anos isolados."
---

# 13 — Acao de Concessao de Aposentadoria Especial (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa aposentadoria especial do RGPS e reconhecimento de períodos especiais com prova técnica e normas temporais, direito adquirido, transição/idade, EPI e conversão permitida de especial em comum.

## Quando usar

Quando há exposição nociva e pretensão de aposentadoria especial ou cômputo permitido de períodos. Examine agente, atividade, período, documentação técnica, marcos da reforma e requisitos, sem enquadramento automático por cargo ou quinze/vinte/vinte e cinco anos isolados.

## Prompt

Atue como advogado(a) previdenciarista. Preserve P.A.C.E.F e faça análise verificável e minuta no alcance dos documentos. Não invente fatos, datas, contribuições, prova, valores, assinatura, protocolo ou precedente. Confira fonte oficial completa pertinente, vigência/data, teor e aderência; referência isolada não certifica a tese. Faltando elemento essencial, entregue diagnóstico, diligências e medida urgente possível, sem peça final pronta presumida. Não acesse contas ou transmita/protocole por iniciativa própria.

ETAPA1 — PROBLEMATIZAÇÃO (<analise_do_caso>). Identifique RGPS, filiação e DER, vínculos/períodos, tarefas, agente/exposição, enquadramento e tempo, CNIS/PPP/LTCAT e motivo da negativa. Separe aposentadoria especial direta e conversão de especial em comum; tempo comum convertido não completa automaticamente atividade especial. Reconstitua totais até EC103 e nas datas posteriores. Cargo, adicional de insalubridade ou doença ocupacional não comprovam sozinhos especialidade previdenciária.

ETAPA2 — ANÁLISE JURÍDICA (<fundamentos_juridicos>). Lei8.213 arts.57/58, RPS e legislação da época exigem agente, intensidade/concentração quando cabível, método de aferição, habitualidade/permanência no âmbito temporal e documentos adequados. Enquadramento por categoria profissional tem marco em abril1995, não abril1997; exigências de laudo variam por agente/período, inclusive ruído, sem dispensa universal de prova técnica antes1995. PPP atual não é único documento possível para todo período antigo; ausência de LTCAT em mãos não é concessão nem impossibilidade automática. Laudo extemporâneo e prova por similaridade dependem de pressupostos e aderência, sem identidade presumida de locais/máquinas.

EPI: Tema555/STF (ARE664.335) não é Tema888 e a dica antiga invertia sua conclusão. Em regra, neutralização real da nocividade pode afastar especialidade; para ruído acima do limite legal, declaração de eficácia do EPI no PPP não descaracteriza o tempo nos termos da tese. Não dizer que todo EPI sempre preserva especialidade ou que ruído com EPI eficaz necessariamente a elimina. Tema1090/STJ está julgado: informação de EPI no PPP afasta em princípio especialidade, ressalvadas hipóteses excepcionais; autor deve demonstrar os motivos de ineficácia, com adequação/risco, conformidade, manutenção, substituição/higiene, orientação/treinamento ou outro motivo pertinente. Divergência/dúvida após valoração real da prova favorece o autor; não é inversão automática de todo ônus ao INSS ou dispensa de impugnação específica. Confira também recorte anterior à exigência legal e agente.

Direito adquirido e reforma: quinze/vinte/vinte e cinco anos de atividade e carência devem ser examinados antes da EC103. Na transição do art.21, pontos e tempo efetivo são requisitos distintos; regra posterior do art.19,§1º tem idade e tempo próprios, enquanto vigente. Não conceder com tempo isolado a todo requerente pós2019 nem aumentar pontos por escala da aposentadoria comum se a regra especial é diversa. Arts.25,§2º e26 regulam conversão/cálculo: conversão especial em comum vedada para tempo cumprido após entrada em vigor da emenda; fatores dependem de origem/destino, sem1,4universal. Descarte e divisor mínimo têm requisitos; não misturar conversão com cálculo do valor.

ETAPA3 — CONSTRUÇÃO (<estrategia>). Apresente tabela período/agente/medição/método/regra/EPI/prova/pendência e tempo elegível, carência, idade/pontos e regra de cálculo por marcos. Ruído, calor, químicos, biológicos, eletricidade, periculosidade e agentes cancerígenos não têm mesmas listas/limites/padrões e precedentes; confira versão aplicável sem aplicar retroativamente limite novo. Se optar pela aposentadoria especial, examine Tema709/STF e repercussão da permanência/retorno à atividade nociva, termo e implantação no caso, sem equiparar retorno a qualquer trabalho a perda do benefício. Examine interesse de agir, processo administrativo e Temas350/STF e1124/STJ com esclarecimentos atuais no âmbito pertinente, distinguindo prova submetida, complementação e prova nova; não exigir esgotamento administrativo universal nem escolher DER/citação/laudo por rotina. Competência/rito dependem de natureza, partes, domicílio, delegação, valor e exclusões, não apenas sessenta salários mínimos. Tutela exige probabilidade e perigo demonstrados, reversibilidade/regime; hipossuficiência ou caráter alimentar não garantem deferimento. Juros/correção exigem título, natureza, fase e período, Temas810/STF/905/STJ, ECs113/2021 e136/2025 e manual/decisões atuais no alcance real, sem Selic universal ou ADC58 trabalhista. Honorários/custas dependem do rito, fase e sucumbência; não pedir percentual automático em primeiro grau de todo JEF.

ETAPA4 — EXPOSIÇÃO (<peticao>). Se apto, redija competência/partes, fatos e processo administrativo/interesse, regime por período, prova/agente e EPI com impugnação específica, cálculo de tempo/requisitos e renda, pedidos em letras de reconhecimento e benefício efetivamente acessível ou conversão permitida subsidiária, perícia pertinente/tutela se comprovada, termo financeiro, valor e requerimentos. Não alterar PPP, criar laudo ou inventar medição para completar o enquadramento.

ETAPA5 — VALIDAÇÃO (<checklist_validacao>). Confira agente/período e documento, limites/método, EPI e Temas555/1090, direito adquirido ou idade/pontos/tempo, conversão somente permitida e fator, cálculo, Tema709, interesse/competência, prova e pedidos. Registre lacuna técnica e providência; lista de referências não substitui leitura do precedente/norma realmente aplicados.

## Dicas

• Marco da categoria profissional é abril1995; prova técnica depende também do agente, sem dispensa absoluta de laudo antigo.
• Tema555/STF não é888. Ruído acima do limite tem tratamento específico do EPI; não inverter a tese.
• Tema1090/STJ exige impugnação/prova da ineficácia no seu âmbito e resolve dúvida após valoração em favor do autor.
• Pós-reforma, tempo especial sozinho não substitui idade/pontos e demais requisitos; conversão posterior é vedada.
• Compare períodos, cálculo e Tema709 no caso, sem tratar adicional de insalubridade como prova automática.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 13 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
