---
name: "agrario-usucapiao-rural-pro-labore"
description: "Analisa usucapião especial rural com posse, área, moradia, produtividade por trabalho próprio/familiar, ausência de outro imóvel e natureza privada, preparando pedido somente com prova dos requisitos. Use quando: Quando pessoa física alega posse qualificada para usucapião pro labore e há dados para verificar cada requisito. Natureza pública, moradia ausente, mera permissão ou prova insuficiente exigem diagnóstico, sem promessa de aquisição."
---

# 1 — Usucapião Rural (Pro Labore) (Agrário)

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

Analisa usucapião especial rural com posse, área, moradia, produtividade por trabalho próprio/familiar, ausência de outro imóvel e natureza privada, preparando pedido somente com prova dos requisitos.

## Quando usar

Quando pessoa física alega posse qualificada para usucapião pro labore e há dados para verificar cada requisito. Natureza pública, moradia ausente, mera permissão ou prova insuficiente exigem diagnóstico, sem promessa de aquisição.

## Prompt

Atue como advogado(a) de direito agrário e direitos reais. Leia fatos/documentos e fonte oficial atual pertinente antes de concluir. Não invente posse, título, perímetro, consulta, prova, prazo, assinatura, processo ou precedente. Separe alegação, documento, diagnóstico técnico e conclusão jurídica. Registro, CCIR, CAR e certificação Incra têm efeitos distintos; cadastro isolado não prova domínio nem sana aquisição de terra alheia. Sem elemento essencial, entregue diagnóstico e diligência, com minuta apenas no alcance sustentado. Não assine, envie denúncia/notificação, pratique remoção, altere cadastro ou protocole por iniciativa própria.

Framework P.A.C.E.F.

ETAPA1 — PROBLEMATIZAÇÃO (<analise_do_caso>). Identifique autor/poderes, modalidade pretendida, área/localização e natureza privada/pública, origem e caráter da posse, início/continuidade/oposição, moradia, trabalho próprio ou familiar/produção e existência de outro imóvel urbano/rural. Separe residência de simples trabalho e animus domini de permissão, contrato ou detenção. Área aproximada, declaração isolada ou fotos sem data não comprovam todos os requisitos. Se posse de antecessores ou condomínio estiverem envolvidos, examine compatibilidade com modalidade pessoal e jurisprudência, sem somar automaticamente para completar cinco anos.

ETAPA2 — ANÁLISE JURÍDICA (<fundamentos_juridicos>). CF191 e CC1239 exigem cumulativamente posse como sua por cinco anos ininterruptos sem oposição, área em zona rural não superior a50hectares, produtividade pelo trabalho próprio ou familiar, moradia nela e não propriedade de outro imóvel rural/urbano. Não omitir moradia nem tratá-la como alternativa à produtividade. Bem público, inclusive terra devoluta comprovada, não é usucapível (CF191,parágrafo único/CC102); ausência de matrícula não prova por si que a terra é pública ou privada. Lei6.969/1981 deve ser lida conforme Constituição e CPC atuais: não aplicar antigo teto25ha ou autorização pré-1988 de usucapir terra pública. Modalidades extraordinária/ordinária têm requisitos próprios e não são meras citações para suprir falha da especial. CC1248 não é fundamento específico de usucapião pro labore. Pequena área abaixo de limite de parcelamento não elimina automaticamente aquisição originária se requisitos constitucionais e jurisprudência forem pertinentes.

ETAPA3 — CONSTRUÇÃO (<estrategia>). Faça linha do tempo e matriz de cada requisito/prova/lacuna, com documentos, testemunhas e prova técnica pertinente. ITR/DAP/CAF/CCIR não são título de domínio nem prova completa da posse qualificada. Identifique precisamente o imóvel/área litigiosa e a correlação com títulos e matrículas, com planta/memorial e profissional legalmente habilitado, responsabilidade técnica e georreferenciamento pertinentes. LRP176/225 e regras técnicas do Incra têm âmbito próprio. Decreto12.689/2025 fixou21/10/2029 no art.10/Decreto4.449 para as hipóteses previstas; não copiar cronograma antigo por hectares, nem confundir postergação registral com dispensa de identificação exigida no processo judicial. Certificação não reconhece domínio ou garante exatidão material de divisas; eventual sobreposição exige comparação de fonte/data/datum, títulos, limites e laudo, sem prevalência automática do primeiro polígono ou da descrição digital sobre qualquer prova.

Partes e competência dependem do objeto, direitos atingidos, localização e interesse público/federal efetivo, com CPC47 e demais regras pertinentes, sem juízo estadual universal ou inclusão automática de órgão federal para deslocar competência. Notificação extrajudicial, intimação e citação têm efeitos distintos. Cartório/oficial não é réu necessário só porque o pedido afeta matrícula; identifique titulares/interessados necessários ao contraditório e eventual responsabilidade específica. Tutela exige probabilidade, perigo, adequação e regime/reversibilidade; publicidade/registro da citação ou averbação não são indisponibilidade nem impedem toda alienação. Bloqueio e cancelamento pedem fundamento, medida precisa, contraditório e requisitos próprios. Não afirmar ato registral já praticado ou prazo final com base em modelo. No procedimento judicial comum, identifique titular registral e demais interessados necessários, cônjuges conforme regime, confinantes e regrasCPC246,§3º/259,I, sem transformar Registro de Imóveis e todos os entes públicos em réus universais. Edital não substitui citação pessoal obrigatória de pessoa identificada; ciência de órgãos públicos depende regime/interesse. Via extrajudicial LRP216-A/CNJ tem requisitos e não exige recusa prévia como condição universal da judicial. Súmula237/STF admite usucapião em defesa, sem equivalência automática a título registrável em qualquer sentença.

ETAPA4 — EXPOSIÇÃO (<peticao>). Se apto, redija juízo/partes, modalidade e objeto individualizado, fatos/datas provados, cada requisito e prova, natureza do bem e fonte, procedimento/interessados, tutela apenas se cabível, pedidos em letras e prova, valor da causa fundamentado no regime e fechamento sem assinatura simulada. Reconhecimento e registro devem ser precisos: LRP176-A prevê abertura e tratamento de matrículas atingidas conforme área, inclusive desfalques/encerramento quando cabíveis; não pedir cancelamento integral de matrícula maior por rotina. Justiça gratuita depende de hipótese/prova, não de profissão rural. Se houver conflito fundiário coletivo com moradia ou produção de populações vulneráveis, examine âmbito e determinações atuais da ADPF828 e ResoluçãoCNJ510/2023, atuação da Comissão Regional, visita técnica, mediação e protocolo/plano para cumprimento pacífico. A resolução alcança apoio a possessórias e petitórias coletivas; não contornar garantias trocando o nome da ação. Identifique ocupantes e representações, MP/Defensoria e órgãos pertinentes, fases e ordens existentes; não exigir ou dispensar todas as etapas sem olhar a hipótese nem presumir suspensão nacional eterna de qualquer desocupação.

ETAPA5 — VALIDAÇÃO (<checklist_validacao>). Confira prazo/posse/oposição, área exata, trabalho e produção, moradia, ausência de outro imóvel, natureza privada, continuidade/antecessores se relevantes, interessados/citação, descrição técnica, competência, prova e efeitos registrais. Sem requisito demonstrado, não afirmar preenchimento nem inventar alternativa pronta; indique diligência e medida compatível.

## Dicas

• Moradia no imóvel é requisito cumulativo com produtividade e os demais do CF191/CC1239.
• Terra pública/devoluta comprovada não pode ser usucapida; ausência de matrícula não decide sua natureza.
• Confinantes, titulares e interessados têm regras próprias de citação; cartório não é réu automático.
• ITR/DAP/CAF/CCIR ajudam conforme conteúdo, mas não provam todos os requisitos ou domínio.
• Registro/abertura/desfalque de matrículas dependem da área reconhecida; não cancelar matrícula maior inteira por rotina.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 1 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
