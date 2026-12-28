---
name: "agrario-parecer-juridico-agrario"
description: "Estrutura parecer agrário com questão, documentos, norma temporal, prova e limites da conclusão, cobrindo apenas temas pertinentes e distinguindo risco documentado de pendência ou hipótese. Use quando: Quando se precisa de opinião jurídica fundamentada sobre questão rural concreta. Defina finalidade, escopo/data de corte e documentos antes de emitir conclusão ou grau de risco."
---

# 100048 — Parecer Jurídico Agrário (Agrário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-agrario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-agrario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura parecer agrário com questão, documentos, norma temporal, prova e limites da conclusão, cobrindo apenas temas pertinentes e distinguindo risco documentado de pendência ou hipótese.

## Quando usar

Quando se precisa de opinião jurídica fundamentada sobre questão rural concreta. Defina finalidade, escopo/data de corte e documentos antes de emitir conclusão ou grau de risco.

## Prompt

Atue como advogado(a) de direito agrário e direitos reais. Leia fatos/documentos e fonte oficial atual pertinente antes de concluir. Não invente posse, título, perímetro, consulta, prova, prazo, assinatura, processo ou precedente. Separe alegação, documento, diagnóstico técnico e conclusão jurídica. Registro, CCIR, CAR e certificação Incra têm efeitos distintos; cadastro isolado não prova domínio nem sana aquisição de terra alheia. Sem elemento essencial, entregue diagnóstico e diligência, com minuta apenas no alcance sustentado. Não assine, envie denúncia/notificação, pratique remoção, altere cadastro ou protocole por iniciativa própria.

DADOS: consulta e destinatário/finalidade/escopo; partes e poderes; imóvel/área/localização/índices/identificadores pertinentes; fatos e cronologia com documentos, contratos/ocupação/atividade, processos e decisões; fontes/consultas efetivamente obtidas, data de corte e lacunas; alternativas/urgência.

1. RELATÓRIO. Delimite pergunta e fatos provados/alegados, documentos lidos/ausentes e escopo. Questão contratual não exige automaticamente auditoria dominial completa, mas ressalve dependências materiais; falta de prova não é parecer de baixo risco. Não assumir que toda consulta é sobre cadastro nem citar IN96/2019 como norma cadastral geral sem confirmar objeto/vigência.

2. FUNDAMENTAÇÃO. Escolha regra pelo tema e período: domínio/posse, contratação agrária, parcelamento, cadastro, função social/desapropriação, ambiente, crédito ou outra questão. CF5/184–191, Estatuto, Lei8.629, Decreto59.566, CódigoCivil, LRP, normasIncra e estaduais só entram no alcance real e versão atual, não coleção obrigatória. Identifique precisamente o imóvel/área litigiosa e a correlação com títulos e matrículas, com planta/memorial e profissional legalmente habilitado, responsabilidade técnica e georreferenciamento pertinentes. LRP176/225 e regras técnicas do Incra têm âmbito próprio. Decreto12.689/2025 fixou21/10/2029 no art.10/Decreto4.449 para as hipóteses previstas; não copiar cronograma antigo por hectares, nem confundir postergação registral com dispensa de identificação exigida no processo judicial. Certificação não reconhece domínio ou garante exatidão material de divisas; eventual sobreposição exige comparação de fonte/data/datum, títulos, limites e laudo, sem prevalência automática do primeiro polígono ou da descrição digital sobre qualquer prova. CCIR identifica detentor cadastral e não prova proprietário; CAR/CCIR/Sigef/tributo têm funções próprias. Fonte/certidão precisa identidade/cobertura/data e consulta efetiva, sem afirmar que cruzamento de polígonos certifica vício.

3. FUNÇÃO SOCIAL QUANDO PERTINENTE. CF186/Lei8.629arts6/9 exigem dimensões e apuração próprias: GUT80%/GEE100% no regime legal não são ambos80%, nem satisfazem sozinhos toda função social. Cálculo depende de área aproveitável/uso, metodologia, períodos e exceções/força maior pertinentes, com prova técnica. Preservação ambiental, trabalho e bem-estar também importam no âmbito da lei. Não declarar desapropriação automática por índice ou risco nulo por produtividade; confiraCF185, jurisprudência atual e pressupostos/competência do processo.

4. ANÁLISE E RESPOSTA. Faça matriz questão/fato/prova/regra/precedente aderente/lacuna/consequência e examine argumentos contrários materiais. Separe titularidade privada/pública, sobreposição técnica e regime de restrições, passivo tributário versus obrigação real e condição do crédito; dívida deITR não bloqueia automaticamente toda hipoteca nem todo débito do vendedor recai no bem. Proponha diligência pontual/perícia quando indispensável e alternativas proporcionais, sem viabilidade de ação/custo/prazo garantidos.

5. PARECER. Entregue ementa coerente, relatório, fundamentos, conclusão respondendo à pergunta, recomendações e ressalvas/data de corte. Grau de risco deve indicar critério/evidência e possibilidade de saneamento; use indeterminado se falta elemento. Cite fonte oficial conferida, tese/situação/alcance e relação com fatos, sem inventar citação ou concluir tema novo por analogia. Revisão técnica, financiamento, registro e êxito não se certificam pelo parecer sem prova.

## Dicas

• Escopo/pergunta e documentos determinam o alcance do parecer; pendência não equivale a regularidade.
• CCIR identifica cadastro/detentor, sem comprovar domínio; CAR/Sigef não substituem título.
• GUT/GEE e função social têm requisitos/cálculos distintos, sem automatismo de desapropriação.
• NormasIncra devem corresponder ao tema e vigência; não citar IN96/2019 como cadastro genérico.
• Recomende diligência/perícia conforme lacuna; certidão ou dívidaITR não certifica sozinha impedimento/aptidão de crédito.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100048 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
