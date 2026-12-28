---
name: "civel-acao-de-peticao-de-heranca"
description: "Reconhecimento de direito sucessório e restituição de herança ou parcela contra quem a possua, com exame da prescrição, partilha anterior, direitos de terceiros e responsabilidade possessória. Use quando: Quando interessado com direito sucessório demonstrável tenha sido preterido e busque restituição. Examinar legitimidade, regime sucessório e eventual cumulação com filiação; a ausência de partilha não torna a pretensão patrimonial imprescritível."
---

# 100005 — Ação de Petição de Herança (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Reconhecimento de direito sucessório e restituição de herança ou parcela contra quem a possua, com exame da prescrição, partilha anterior, direitos de terceiros e responsabilidade possessória.

## Quando usar

Quando interessado com direito sucessório demonstrável tenha sido preterido e busque restituição. Examinar legitimidade, regime sucessório e eventual cumulação com filiação; a ausência de partilha não torna a pretensão patrimonial imprescritível.

## Prompt

Redija análise ou inicial de petição de herança para revisão profissional com {{fatos}}, {{decujus}}, {{qualidade_herdeiro}}, {{fundamento}}, {{herdeiros_reus}}, {{partilha_realizada}}, {{data_partilha}} e documentos.
1. CC1824–1825: identificar direito sucessório e possuidor da herança com ou sem título; definir legitimidade e polos, sem tratar cessionário automaticamente como titular do estado de herdeiro. Art1825 permite demanda abranger acervo, mas individualizar direito/benefício e pedido de quem propõe. Apurar quota após regime de bens, vocação, testamento, dívidas e outras relações, não presumir percentual.
2. Prescrição patrimonial: regra205 de dez anos, com marco na abertura da sucessão conforme Tema1200/STJ; ajuizamento de reconhecimento de filiação não impede/suspende/interrompe por si a fluência, independentemente do trânsito. Não contar da partilha nem declarar imprescritível antes dela. Investigar impedimentos/suspensões legais específicos, inclusive incapacidade juridicamente relevante, sucessões antigas e transição, sem apagar exceções por fórmula absoluta. Separar investigação de filiação imprescritível da pretensão patrimonial, Súmula149/STF.
3. Cumulação com investigação pode ser adequada, mas depende de legitimidade, competência, requisitos327 e procedimento compatível; não obrigar ajuizamento conjunto nem esperar sentença de filiação para só então cuidar do prazo patrimonial.
4. Partilha anterior: ler natureza, partes, forma e trânsito; distinguir petição de herança e vias de impugnação/rescisão/anulação/sobrepartilha, seus pressupostos e efeitos. Não ordenar automaticamente anulação parcial ou sobrepartilha sem definir alcance subjetivo e medida adequada. Preservar contraditório dos atingidos.
5. Possuidor:1826 remete a1214–1222. Boa-fé e má-fé dependem de fatos; a partir da citação aplica-se disciplina de má-fé e mora. Frutos do possuidor de má-fé contam de quando essa condição se estabelece, NÃO sempre do óbito; despesas, benfeitorias, perdas e deterioração têm regras próprias. Não confundir ciência da existência de alguém com prova automática de toda má-fé desde abertura.
6. Terceiros:1827parágrafo único preserva alienações ONEROSAS pelo herdeiro aparente a terceiro de boa-fé; analisar responsabilidade do possuidor originário pelo valor e outras hipóteses, sem buscar restituição física universal.1828: herdeiro aparente de boa-fé que pagou legado não deve equivalente ao verdadeiro sucessor, ressalvada pretensão contra recebedor.
7. Companheiro: conferir Tema809/STF, regime1829 e modulação em face de partilha transitada/escritura e situação temporal, sem dizer que toda partilha antiga se reabre. Usar fonte oficial e fundamentos aplicáveis, não equivalência irrestrita em qualquer tema sucessório.
8. Tutela e publicidade registral: justificar medida proporcional, identificar matrículas e natureza do ato, requerer modalidade registral legalmente cabível; não citar167II12LRP como autorização genérica de averbação da ação. Não indisponibilizar tudo automaticamente.
9. Formular direito sucessório, restituição/efeitos cabíveis e frutos/compensações individualizados, com prova e valor motivado.
CONTROLES: ler inventário, declarações, títulos, partilha e processos conexos completos. Coletar óbito, relações familiares, capacidade/idade, domicílios, representação, bens, posses, alienações, datas e prova. Não inventar preterição, quota, dolo, intimação, trânsito em julgado ou tempestividade. Aplicar lei da sucessão e transições, competência/organização judiciária e regras de cumulação/conexão pertinentes, sem afirmar rito e juízo universais. Prova documental insuficiente exige tratamento processual apropriado, não conclusão automática. Pedidos e valor da causa devem corresponder ao benefício efetivamente discutido (CPC292), com memória, sem estimativa arbitrária ou duplicidade. Custas/honorários conforme regime, sem percentual universal. Revelia tem limites344–345; intervenção do MP quando legalmente cabível não equivale a legitimidade ativa ordinária. Tutela de urgência exige probabilidade e perigo nos termos300; tutela de evidência311 dispensa demonstração de perigo e exige hipótese legal própria, observados contraditório e limites da concessão liminar. Em ambas, fundamentar adequação e proporcionalidade, sem indisponibilidade automática de todo patrimônio. Juros/correção e frutos exigem marcos/fundamentos próprios, com regime temporal, sem Selic cumulada com correção nela compreendida. Se gratuidade requerida, observar ADC80/modulação e provas pertinentes. Não comunicar acusações a terceiros, MP ou fisco automaticamente; ilícito penal/tributário exige pressupostos próprios. Listar lacunas e fontes na revisão, sem apresentar dados não preenchidos como peça pronta.

## Dicas

• Tema1200: abertura da sucessão, não partilha; ação de filiação não paralisa por si o prazo patrimonial.
• Verificar impedimentos legais e transições antes de concluir prescrição.
• Má-fé/frutos: marco comprovado da má-fé, com disciplina1826a partir da citação, não óbito universal.
•1827 protege adquirente oneroso de boa-fé;1828 possui ressalva para legado pago pelo aparente.
• Cumulação e efeito sobre partilha dependem de competência, sujeitos e procedimento.
• Tema809 exige conferir modulação; medida registral/cautelar não é automática.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100005 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
