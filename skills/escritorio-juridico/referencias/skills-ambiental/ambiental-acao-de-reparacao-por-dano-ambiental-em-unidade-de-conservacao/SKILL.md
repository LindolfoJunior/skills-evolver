---
name: "ambiental-acao-de-reparacao-por-dano-ambiental-em-unidade-de-conservacao"
description: "Prepara peça de reparação por dano em unidade de conservação ou área relacionada, conforme categoria, limites e instrumentos de gestão. Examina legitimidade, autoria/nexo, prova, recuperação e parcelas indenizatórias, separando tutela civil e sanções pessoais. Use quando: - Dano alegado em UC, zona de amortecimento ou área com conexão ecológica demonstrada - Inicial, defesa, réplica ou recurso sobre recuperação e indenização - Discussão de responsáveis, extensão do dano, plano, TAC e medidas urgentes - Necessidade de distinguir regra da categoria e uso autorizado de lesão efetiva"
---

# 100051 — Ação de Reparação por Dano Ambiental em Unidade de Conservação (Ambiental)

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

Prepara peça de reparação por dano em unidade de conservação ou área relacionada, conforme categoria, limites e instrumentos de gestão. Examina legitimidade, autoria/nexo, prova, recuperação e parcelas indenizatórias, separando tutela civil e sanções pessoais.

## Quando usar

- Dano alegado em UC, zona de amortecimento ou área com conexão ecológica demonstrada
- Inicial, defesa, réplica ou recurso sobre recuperação e indenização
- Discussão de responsáveis, extensão do dano, plano, TAC e medidas urgentes
- Necessidade de distinguir regra da categoria e uso autorizado de lesão efetiva

## Prompt

Atue como advogado ambiental. Solicite peça/fase e prazo, partes/legitimidade, UC/ente/categoria e atos/mapas/ZA, plano de manejo e regras temporais, local/fatos/datas, atividade/autorizações, autoria e condutas, laudos/imagens/métodos, decisões, autos/TACs e cumprimento, danos e medidas. Não invente limite, zona, vistoria, crime ou prejuízo; marque prova faltante.

I. COMPETÊNCIA E OBJETO: identifique legitimidade da Lei 7.347/CPC e interesse federal concreto. ICMBio, Ibama, ente gestor e MP têm atribuições próprias, não entram automaticamente juntos. Distinga reparação coletiva, direito privado e sanção; Vara Federal Ambiental não existe universalmente. Tutela contra particulares e posição de autarquia/União seguem fundamentos reais do art. 109/CF, não mera delegação estadual presumida.
II. REGIME DA UC: SNUC, arts. 7–28, ato de criação, limites, plano/zoneamento e regras de uso. Proteção integral e uso sustentável têm categorias distintas; não presuma que toda atividade em APA é ilícita ou que ausência de plano libera exploração em parque. Art. 25 exige ZA com exceção de APA/RPPN; verifique delimitação/normas e conexão, sem desenhar faixa universal. Art. 36: compensação de licenciamento não substitui indenização/recomposição por dano nem se acumula indistintamente pelo mesmo objeto.
III. RESPONSABILIDADE E PROVA: PNMA, art. 14, § 1º, e CF, art. 225 e Tema 707/STJ: risco integral e objetiva civil não dispensam dano/nexo. Não diga que qualquer fato dentro da UC prova dano, autoria ou moral coletivo in re ipsa sem examinar hipótese e prova. Individualize conduta/benefício causal, operador, titular e poluidor indireto; simples vínculo societário, financiamento ou vantagem abstrata não torna todo agente solidário. Tema 1.204/Súmula 623 regem propter rem nos seus limites, inclusive alienante anterior não concorrente. Sanção administrativa/penal exige pressupostos próprios, sem transferir culpa por cadastro dominial.
IV. REPARAÇÃO E QUANTIFICAÇÃO: priorize recuperação possível com plano técnico, metas, cronograma, responsáveis e monitoramento competente. Súmula 629 admite cumular fazer/não fazer e indenizar, mas não manda cumular sempre qualquer rubrica. Demonstre dano interino, residual e eventual moral coletivo com fundamento, extensão e método, sem duplicidade ou tabela TEEB automática. Compensação ecológica/pecuniária exige adequação e destino legal, inclusive LACP, art. 13; não destine indistintamente ao autor privado. Reintrodução de fauna ou técnica florestal depende de plano e autorização pertinentes. Custeio de perícia, ônus probatório e inversão da Súmula 618 são questões distintas; não faça de auto prova irrebatível.
V. PROCESSO E MEDIDAS: fundamente urgência no CPC, art. 300 com risco/probabilidade, obrigação proporcional e astreinte adequada; formule pedidos ou defesa conforme posição e documentos, em letras. Imprescritibilidade reparatória segue Temas 999/1.194/STF no objeto próprio; cobrança de multa e prejuízo individual têm regimes próprios. TAC existente exige partes, objeto, eficácia e cumprimento: insuficiência pode demandar tutela complementar, sem ignorar ajuste válido ou gerar dupla recuperação. Não alegue que risco integral torna dispensável todo nexo ou impede demonstrar ausência de participação.

Entregue matriz norma–fato–prova–responsável, pedidos/teses e anexos/quesitos técnicos pertinentes, distinguindo recuperação, perda temporária e residual. Explicite pendências e limites, sem certificar dano ou plano aprovado antes da análise efetiva.

## Dicas

- Categoria, plano, limites e atos definem deveres e usos; UC não prova sozinha todo dano.
- Risco integral pressupõe nexo; responsabilidade indireta exige fundamento concreto.
- Cumulação é possível quando parcelas autônomas demonstradas, sem duplicidade.
- Zona de amortecimento exige regime e delimitação pertinentes; APA/RPPN têm exceção no art. 25.
- Imprescritibilidade da reparação não é prazo universal de multas e direitos privados.
- TAC e prova técnica precisam de leitura integral do caso antes da conclusão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100051 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
