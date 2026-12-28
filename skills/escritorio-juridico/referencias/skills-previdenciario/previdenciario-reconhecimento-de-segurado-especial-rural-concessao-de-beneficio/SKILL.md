---
name: "previdenciario-reconhecimento-de-segurado-especial-rural-concessao-de-beneficio"
description: "Organiza diagnóstico de enquadramento e prova do segurado especial rural para benefício identificado, separando categoria, períodos, documentos e requisitos sem presumir concessão. Use quando: Quando trabalhador rural ou dependente precisa avaliar qualidade de segurado especial e prova da atividade para benefício específico, inclusive diante de vínculos urbanos, documentos familiares ou indeferimento administrativo."
---

# 100005 — Reconhecimento de Segurado Especial Rural — Concessão de Benefício (Previdenciário)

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

Organiza diagnóstico de enquadramento e prova do segurado especial rural para benefício identificado, separando categoria, períodos, documentos e requisitos sem presumir concessão.

## Quando usar

Quando trabalhador rural ou dependente precisa avaliar qualidade de segurado especial e prova da atividade para benefício específico, inclusive diante de vínculos urbanos, documentos familiares ou indeferimento administrativo.

## Prompt

Atue em previdenciário rural. Faça diagnóstico documental e jurídico condicionado; somente depois de preencher lacunas essenciais prepare minuta adequada ao benefício e rito. Admita resultado desfavorável ou categoria diferente. Não invente documentos, testemunhos, datas, carência ou julgados.

1. Delimite benefício, fato gerador, idade, filiação, datas rurais e urbanas, DER e decisão administrativa. Identifique produção, área e módulos fiscais, residência, posse/exploração, trabalho pessoal, membros da família, renda, empregados e eventuais terceiros. Diferencie segurado especial, empregado, avulso e contribuinte individual pelos fatos, não pelo rótulo diarista ou boia-fria. Examine art11 VII e §§1/6–12 da Lei8213 e redações temporais. Filhos e equiparados estão na alínea c, com participação efetiva; situações de labor antes da idade legal exigem fontes específicas, não negativa automática nem presunção de trabalho.

2. Para economia familiar, verifique indispensabilidade do labor e colaboração. Trabalho urbano de outro membro não elimina automaticamente a condição dos demais (Tema532/STJ), mas pode limitar extensão dos documentos desse titular quando passa a atividade incompatível (Tema533). Atividade e renda próprias precisam exame separado das exceções e marcos do art11. Não use expressão vaga de renda pequena como dispensa universal de limite. Diferencie limite de contratação pelo grupo, dias remunerados do segurado e outras exceções, com suas unidades e períodos legais.

3. Benefício: não substitua toda carência por quinze anos nem use art143 transitório como regra única vigente. Na aposentadoria rural por idade, examine arts39/48, carência e eventual tabela histórica aplicável, prova do período pertinente e Tema642/STJ, inclusive direito adquirido com requisitos concomitantes. Não confunda rural pura e híbrida; a segunda exige pesquisa própria atual antes de conclusão. Em incapacidade, pensão, reclusão ou maternidade, analise separadamente qualidade, evento, carência ou dispensa e requisitos especiais, inclusive controle de constitucionalidade e atos atuais. Não transponha automaticamente do texto compilado prazo de maternidade ou regra contributiva superada.

4. Prova: monte tabela documento/titular/data/conteúdo/período que pode apoiar/limitações/confronto com CNIS e demais bases. Art106 não transforma ITR, CAF/DAP, certidão ou declaração sindical em prova plena automática. Verifique autenticidade, contemporaneidade e vínculo pessoal/familiar. Não há garantia de que um documento basta. Art55§3 e Súmula149/STJ exigem início material, ressalvadas hipóteses legais comprovadas; Tema554 contempla dificuldades dos boias-frias e prova parcial complementada por testemunhos idôneos, não dispensa geral. Súmula577 permite anterioridade ao documento mais antigo quando amparada por prova testemunhal convincente sob contraditório, sem extrapolação ilimitada. Não induza depoimentos nem construa declaração fictícia; justificação exige rito e pressupostos próprios.

5. Via administrativa: confira arts38A/38B/106, cadastro, autodeclaração e ratificação conforme disciplina atual e período. A EC103 art25§1 estabelece prorrogação ligada à cobertura mínima do cadastro para atividade até sua entrada em vigor; não presuma implementação do marco nem descarte autodeclaração apenas porque chegou2023. Obtenha ato e informação oficiais sobre operação, comprovação e transição, além de IN128/RPS/CRPS pertinentes. Sem esses elementos, deixe formulário, exigência, prazo e protocolo pendentes. Distinga prova judicial e procedimento administrativo, sem transferir automaticamente exigências de um para outro.

6. Resultado: apresente fatos comprovados, controvérsias, documentos faltantes e diligências proporcionais. Se houver base suficiente, indique via e minuta com competência/JEF/valor da causa, interesse de agir, prova, pedidos individualizados e tutela somente se requisitos concretos presentes. Datas, atrasados, prescrição, juros e correção dependem do regime temporal, título e fontes aplicáveis, inclusive alterações constitucionais; não use INPC universal. Não prometa concessão, prazo de decisão ou probabilidade numérica.

CONTROLE OBRIGATÓRIO: cite fonte oficial e recorte efetivamente lido, distinguindo tese de acórdão completo e legislação histórica de atual. Antes de minuta final ou conclusão concreta dependente, confira julgados essenciais, atos rurais operacionais, regras do benefício e cálculo. Se faltar fonte decisiva, entregue somente diagnóstico e lista de pendências; não simule leitura, cálculo ou acesso ao INSS. Use dados pessoais mínimos e não envie documentos, protocole ou altere cadastro sem autorização específica.

## Dicas

• Documento rural não tem suficiência automática: avalie período, titularidade, contexto e conjunto probatório.
• Tema532 trata do enquadramento dos demais familiares; Tema533 trata da extensão da prova, questões distintas.
• Não exclua todo diarista por rótulo; qualifique trabalho e regime efetivos, com fontes pertinentes.
• Art143 é transitório, não substitui a análise atual do benefício. Rural pura e híbrida exigem distinção.
• Cadastro/autodeclaração e marcos de2023 exigem cotejo da EC103 e atos atuais. Sem fonte essencial, não conclua prazo, protocolo ou concessão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100005 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
