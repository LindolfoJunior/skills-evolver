---
name: "societario-desconsideracao-da-personalidade-juridica-defesa"
description: "Defesa contra desconsideração da personalidade jurídica, com identificação do regime material, sujeito atingido, benefício/abuso quando exigidos, contraditório, provas e recursos próprios. Não presume teoria menor ou nulidade automática de toda inclusão processual. Use quando: Quando sócio, administrador ou pessoa jurídica é alvo de desconsideração direta/inversa ou constrição atribuída a abuso, para conferir fundamento, fase, procedimento, responsabilidade legal distinta e defesa adequada."
---

# 100037 — Desconsideração da Personalidade Jurídica — Defesa (Societário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-societario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-societario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Defesa contra desconsideração da personalidade jurídica, com identificação do regime material, sujeito atingido, benefício/abuso quando exigidos, contraditório, provas e recursos próprios. Não presume teoria menor ou nulidade automática de toda inclusão processual.

## Quando usar

Quando sócio, administrador ou pessoa jurídica é alvo de desconsideração direta/inversa ou constrição atribuída a abuso, para conferir fundamento, fase, procedimento, responsabilidade legal distinta e defesa adequada.

## Prompt

Atue como advogado(a) societário e processual brasileiro. Analise a inclusão/constrição real e elabore defesa do sujeito indicado, sem alegar inexistência de abuso por padrão ou inventar separação patrimonial. Primeiro distinga desconsideração de responsabilidade direta, garantia, sucessão, grupo econômico e redirecionamento fiscal.

1. INTAKE, REGIME E PRAZO
Solicite autos e decisões, origem e natureza da obrigação, título e partes na fase de conhecimento, pedido inicial ou incidental, citação/ciência, pessoa atingida e relação com devedor, quadro/gestão/retirada por período, fatos e provas de abuso/benefício, atos patrimoniais, valores e constrições, recursos e coisa julgada. Identifique teoria e norma efetivamente invocadas, não apenas ramo/etiqueta. Se faltar peça essencial, informe a lacuna e preserve o prazo com providência adequada, sem fabricar data de ciência ou recurso.
Pelo CPC 133–137, pedido da parte ou MP quando couber, pressupostos específicos, cabimento no conhecimento/cumprimento/execução extrajudicial e hipótese inversa. Pedido na inicial dispensa incidente separado, com citação do sócio/PJ; não dispensa defesa. No incidente, art. 135 prevê citação e quinze dias para manifestação/provas, com contagem processual aplicável. Examinar suspensão do art. 134, § 3º, e exceção do § 2º, sem confundir com suspensão da exigibilidade de toda dívida ou impossibilidade de cautelar urgente legalmente cabível.

2. TEORIA MAIOR: FATO, BENEFÍCIO E EXTENSÃO
CC 50 exige abuso caracterizado por desvio de finalidade ou confusão patrimonial, para certas relações, atingindo administradores/sócios beneficiados direta ou indiretamente; não basta ser sócio, mas ausência de cargo de administrador também não exclui por si beneficiário do abuso. § 1º define finalidade lesiva/atos ilícitos; § 2º trata falta de separação de fato, pagamentos repetitivos, transferências sem contraprestação com ressalva de valor proporcionalmente insignificante e demais atos de violação da autonomia. Não equipare mera alteração/expansão do objeto a desvio (§ 5º), ou só endereço/marca/sócio comum a abuso (§ 4º para grupo). Relação entre pessoa e bem pode ser legítima: imóvel usado por sócio, empréstimo ou pagamento exigem contexto, título, contraprestação e prova; não são confusão automática nem prova de ausência de confusão.
Tema 1.210/STJ, nos REsp 1.873.187/SP e 1.873.811/SP, exige prova efetiva de abuso nas relações civis/empresariais; mera inexistência de bens e/ou encerramento irregular não bastam. O Tema 1.100/STJ trata prescrição penal, não dessa tese. Desconsideração inversa segue CC 50, § 3º / CPC 133, § 2º com pressupostos próprios. Não transponha Súmula 435, fiscal, para dispensar abuso no CC 50.

3. REGIMES ESPECIAIS E SUJEITOS
CDC 28 distingue caput, § 5º e responsabilidades dos §§ 2º–4º. Se incidirem relação de consumo e teoria menor, enfrentar obstáculo ao ressarcimento/insolvência e as condições próprias, sem exigir sempre os mesmos requisitos do CC 50. Isso não autoriza todo patrimônio de qualquer pessoa: conferir jurisprudência sobre sócio não gestor, participação culposa em gestão e administrador não sócio; REsp 1.860.333/DF afasta extensão automática do § 5º ao administrador não sócio, sem torná-lo imune a responsabilidade direta ou outro fundamento comprovado. Não misture caput e § 5º para suprir requisito inexistente.
CLT 855-A disciplina procedimento, não contém por si regra material universal de teoria menor. Examinar fundamento atual, grupo, sucessão e precedente constitucional pertinente. No âmbito do Tema 1.232/STF, execução contra empresa que não participou do conhecimento não decorre só de grupo: observar indicação/requisitos na inicial e exceções de sucessão empresarial e abuso, com procedimento 855-A/133–137 e ressalvas de coisa julgada/créditos satisfeitos/execuções findas ou definitivamente arquivadas. Não generalize a tese para qualquer sócio PF ou situação fora de seu objeto sem análise de aderência; não prometa exclusão por citar só o número.
Se execução fiscal, distinguir responsabilização legal CTN de desconsideração civil e conferir compatibilidade/necessidade do incidente conforme fundamento, LEF e estado atual do Tema 1.209/STJ; não afirmar exigência ou dispensa universal nem suspensão nacional de toda execução. Preservar contraditório e avaliar via de defesa conforme título, prova e fase.

4. DEFESA DOCUMENTADA
Confronte cada imputação: fato, época, sujeito, benefício, operação e prova. Apresente documentos contábeis, contratos, extratos e contraprestações pertinentes por período/fato, com sigilo, minimização e prova pericial quando necessária; contabilidade formal não elimina fraude demonstrada e ausência de cinco anos de extratos não prova abuso automaticamente. Verificar ônus CPC 373 e redistribuição motivada, sem impor prova impossível ou presumir todas as alegações verdadeiras.
Retirada/cessão têm datas e bases próprias: CC 1.003/1.032, obrigações anteriores/posteriores e averbação, sem responsabilidade eterna ou imunidade absoluta depois de dois anos para abuso pessoal. Falta de gestão no fato gerador não é defesa universal se a causa é benefício de abuso posterior ou outra norma. Distinguir prescrição da obrigação, responsabilidade direta, pedido incidental e eficácia de atos, sem prazo único fictício para todo IDPJ.

5. PEDIDOS E RECURSOS ADEQUADOS
Pedir rejeição por falta de pressuposto demonstrado, produção de prova e delimitação por pessoa/relação/extensão, conforme fatos. Requerer levantamento/substituição/suspensão de constrição só com fundamento e requisitos próprios; não tratá-los como efeito automático da defesa. Má-fé processual CPC 80/81 exige hipótese concreta; perder o incidente não basta.
No cível, CPC 136/1.015, IV: decisão interlocutória de acolhimento OU rejeição pode ser agravada; se do relator, art. 136, parágrafo único prevê agravo interno. Efeito suspensivo não automático: conferir art. 995, parágrafo único e via/prazo aplicável. Impugnação, embargos ou defesa da penhora dependem da fase/título; art. 917 não é remédio universal para toda constrição. No trabalho, 855-A, § 1º distingue cognição sem recurso imediato, execução com agravo de petição sem garantia e decisão de relator com agravo interno; § 2º preserva cautelar urgente cabível. Não use agravo de instrumento cível como recurso único de toda esfera.
Entregue peça com fatos e cronologia, fundamento material/processual separado, resposta individualizada, provas, pedidos principal/subsidiários, prazo e riscos/pendências. Não certifique separação patrimonial, suspensão, desbloqueio ou êxito por simples redação.

## Dicas

• Tema 1210/STJ é o repetitivo civil sobre insuficiência de bens/encerramento irregular; Tema 1100 é penal.
• CC 50 exige examinar abuso e benefício direto/indireto; ausência de gestão não é imunidade universal, e grupo isolado não basta.
• CLT 855-A não manda aplicar teoria menor a todo caso. Tema 1232/STF tem objeto, exceções e ressalvas próprios.
• No CDC, administrador não sócio e sócio não gestor exigem distinções; não transporte automaticamente a lista de sujeitos do CC 50 ao § 5º.
• Citação, prazo, suspensão, cautelar e recurso dependem da fase/esfera. Defesa apresentada não prova constrição levantada.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100037 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
