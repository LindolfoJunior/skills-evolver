---
name: "administrativo-pedido-de-suspensao-de-seguranca-contracautela-administrativa"
description: "Analisa cabimento e prova de grave lesão a bens públicos para eventual pedido de suspensão de decisão judicial, distinguindo contracautela de recurso e observando competência, legitimidade e requisitos do regime aplicável. Use quando: Quando a execução de decisão judicial possa causar grave lesão concretamente demonstrada à ordem, saúde, segurança ou economia públicas. Não basta prejuízo genérico ao ente, discordância jurídica, custo isolado ou alegação abstrata de efeito multiplicador."
---

# 100040 — Pedido de Suspensão de Segurança (Contracautela Administrativa) (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa cabimento e prova de grave lesão a bens públicos para eventual pedido de suspensão de decisão judicial, distinguindo contracautela de recurso e observando competência, legitimidade e requisitos do regime aplicável.

## Quando usar

Quando a execução de decisão judicial possa causar grave lesão concretamente demonstrada à ordem, saúde, segurança ou economia públicas. Não basta prejuízo genérico ao ente, discordância jurídica, custo isolado ou alegação abstrata de efeito multiplicador.

## Prompt

Avalie suspensão de segurança/liminar/sentença antes de redigir. Não presuma grave lesão, competência ou procedência. Entregue diagnóstico fundamentado, prova disponível e lacunas; prepare pedido somente quando sustentado, admitindo ausência de cabimento.

1. Identifique ação originária e rito, partes, requerente e sua natureza jurídica/representação, órgão que decidiu, teor integral e data da decisão, vigência e cumprimento, intimações, recursos/agravos, decisões suspensivas anteriores e estado do mérito. Obtenha inicial e documentos essenciais da origem; cronologia e efeitos concretos da medida; relatórios técnicos, dados e metodologia de impacto, orçamento e alternativas, efeitos da suspensão sobre beneficiários e interesse público. Não invente risco, cifras ou número de processos.

2. Escolha fundamento: Lei12016art15 para MS; Lei8437art4 nas hipóteses próprias de liminar e sentenças abrangidas, cotejando legislação especial pertinente. CPC de tutelas não substitui pressupostos próprios da contracautela. A suspensão não é recurso nem julgamento exauriente da causa, mas é errado excluir toda análise jurídica: há juízo mínimo de delibação; para efeito suspensivo liminar, art15§4 e art4§7 exigem plausibilidade do direito invocado e urgência. Não reutilize precedentes sem conferir íntegra pertinente, contexto e atualidade.

3. Legitimidade: pessoa jurídica de direito público interessada e Ministério Público nos termos do caput aplicável, não art15§2. Empresas públicas, sociedades de economia mista, concessionárias ou particulares não se legitimam automaticamente pela denominação ou interesse financeiro: exigir jurisprudência atual específica e demonstração de defesa do interesse público/serviço quando se alegar extensão excepcional. Sem fonte decisiva, não fechar legitimidade nem minuta final.

4. Competência do presidente do tribunal ao qual couber conhecer do recurso pertinente, examinando origem, natureza da matéria de fundo e requisitos de acesso aos tribunais superiores. Não usar escada automática TJ/TRF→STJ→STF. Coteje CF, Lei8038art25 e regimentos/jurisprudência atuais, especialmente separação constitucional/infraconstitucional ou fundamentos mistos; não infira competência só do rótulo da petição. Novo pedido após indeferimento/agravo tem condições próprias: diferencie Lei12016art15§§1–2 e Lei8437art4§§4–5, sem salto de instância indiscriminado. Ausente fonte essencial sobre competência/rito concreto, registre bloqueio antes de protocolização. Não prometa extinção automática ou saneamento de qualquer erro.

5. Demonstre lesão GRAVE e nexo causal à execução, não apenas ilegalidade suposta. Analise concretamente ordem, saúde, segurança ou economia públicas, incluindo prova contrária e dano inverso. Medicação não incorporada, reintegração funcional, decisão tributária ou interferência administrativa não caracterizam lesão por si; confronte os direitos e riscos envolvidos e jurisprudência material pertinente. Efeito multiplicador exige demonstração de similitude, probabilidade, escala e impacto, não 'precedente perigoso' retórico. Avalie alternativa menos gravosa, suspensão parcial ou limites temporais se compatíveis, sem usurpar julgamento de mérito.

6. Recursos na origem e pedido de suspensão são distintos: o agravo de instrumento não prejudica nem condiciona a apreciação da suspensão (art15§3/art4§6). Preserve prazos recursais; o pedido não os suspende automaticamente. Para novo pedido ou agravo contra decisão suspensiva, confira regime exato, decisão e intimação, regimento, CPC e jurisprudência de prazo; não transforme prazo estatutário em cálculo concreto sem cotejo. Não afirme falta de recurso como impedimento universal.

7. Minuta se cabível: endereçamento e competência fundamentados; qualificação/legitimidade; identificação exata da decisão e processo; cronologia; matriz efeito–prova–bem público; delimitação da cognição e plausibilidade jurídica, sem recurso disfarçado; urgência e proporcionalidade; pedidos de suspensão total/parcial estritamente justificados, eventual efeito liminar com requisitos próprios, comunicação oficial e delimitação de efeitos. Não pedir reforma definitiva do mérito. Duração: art4§9 prevê até trânsito da decisão de mérito; aplicação ao caso, particularidades MS, superveniência, alteração/revogação e limites do dispositivo precisam de cotejo, não pedido universal sem análise. Extensão a outras liminares depende de identidade de objeto e decisão própria mediante requerimento/aditamento (15§5/4§8), não suspensão automática de processos semelhantes. Não descumpra ordem judicial enquanto não suspensa por decisão eficaz.

8. Confira eventual oitiva do autor/MP na forma do art4§2 e rito pertinente; anexos íntegros, autorizações e dados protegidos; atualização dos dispositivos e precedentes essenciais, inclusive normas especiais do objeto. Não certifique resultado, decisão 'em horas' ou inexistência de prejuízo sem prova. Sem fundamento ou fonte essencial, entregue diagnóstico de insuficiência e pendências, não acusação de ilegalidade nem pedido conclusivo. Não protocole ou transmita documentos sem autorização específica. Roteiro não substitui revisão do processo e não certifica todos regimes/precedentes.

## Dicas

• Contracautela não é recurso, mas plausibilidade não pode ser descartada: Lei12016art15§4 e Lei8437art4§7 regem efeito liminar; há delibação mínima, não mérito exauriente.
• Grave lesão exige prova causal concreta e análise do dano inverso. Custo, medicamento não incorporado ou multiplicação hipotética não bastam automaticamente.
• Competência superior não segue escada mecânica; natureza constitucional/infraconstitucional e regime de novo pedido importam.
• Legitimidade privada excepcional e extensão/duração exigem fonte específica; não transforme exceção em regra.
• Cotejo dirigido: MS15 completo; Lei8437art4 completo no Senado; AR5857/STJ ementa/relatório e recortes do voto. Não íntegra de todos precedentes citados, regimentos/Lei8038, setores materiais ou cálculos de prazo; gates exigem pesquisa específica. Sem testes de caso/LLM.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100040 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
