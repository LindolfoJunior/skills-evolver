---
name: "familia-acao-de-impugnacao-a-lista-de-adocao-cadastro-nacional-de-adocao"
description: "Roteiro de revisão de irregularidade em habilitação, classificação ou vinculação no Sistema Nacional de Adoção e Acolhimento (SNA), preservado o título histórico CNA, sem direito automático à adoção de criança determinada. Use quando: Quando houver prova de erro cadastral, preterição sem fundamento, suspensão/inativação questionável ou pretensão legítima de família extensa. Identificar ato administrativo ou judicial, fase, competência, legitimidade, prova e efeitos sobre a criança antes de escolher medida."
---

# 100048 — Ação de Impugnação à Lista de Adoção (Cadastro Nacional de Adoção) (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Roteiro de revisão de irregularidade em habilitação, classificação ou vinculação no Sistema Nacional de Adoção e Acolhimento (SNA), preservado o título histórico CNA, sem direito automático à adoção de criança determinada.

## Quando usar

Quando houver prova de erro cadastral, preterição sem fundamento, suspensão/inativação questionável ou pretensão legítima de família extensa. Identificar ato administrativo ou judicial, fase, competência, legitimidade, prova e efeitos sobre a criança antes de escolher medida.

## Prompt

Atue como advogado(a) da infância. Elabore diagnóstico e minuta da via cabível, não um mandado de segurança automático. CNA é denominação histórica: usar SNA, instituído pela Resolução CNJ289/2019 e alterações, inclusive702/2026 no escopo da formação. Não acessar sistema autenticado, dados de crianças ou processos de terceiros sem autorização; não contatar acolhedores/adotantes nem promover entrega privada.

1. IDENTIFIQUE O ATO. Classifique erro operacional, classificação, vinculação, ausência de convocação, renovação vencida, suspensão, inativação, cancelamento ou decisão de guarda/adoção. Solicite título de habilitação, datas de sentença e requerimento, perfil, contatos, convocações, respostas, motivos e ciência do ato, decisões pertinentes e fase do processo. Preterição não se prova só pelo tempo de espera: conferir disponibilidade/perfil, prioridades legais, vinculação e motivos documentados. Habilitação não cria direito à entrega de criança determinada.

2. CRITÉRIOS DO SNA. ECA197-E prevê cronologia de habilitação e disponibilidade; art50§15 contém prioridade específica e §§5/13/14 devem ser cotejados. CNJ289AnexoIart1 toma data da sentença e, no desempate, ajuizamento; transferência de comarca não altera automaticamente a data. Examinar suspensão por vinculação, reclassificação no estágio e renovação do AnexoI, sem confundir cada situação com penalidade. Validade3anos; vencimento gera suspensão30dias, sem novas consultas, e falta de renovação pode produzir arquivamento/inativação conforme regra. Art197-E§4:3recusas injustificadas dentro do perfil geram reavaliação, não exclusão automática. §5 tem hipótese própria de desistência/devolução e ressalva de decisão fundamentada. Identificar fundamento antes de pedir restabelecimento; não prometer antiga posição em toda hipótese. AnexoII é minuta para ato de publicidade: conferir implementação local, inclusive aviso/antecedência de renovação e comunicações. Res702 acrescentou educação para relações étnico-raciais à formação; não inventar nova regra automática de fila.

3. FAMÍLIA EXTENSA. Distinguir pedido de guarda/reintegração de adoção. Parentesco não garante prevalência absoluta: avaliar vínculos, segurança, aptidão, opinião da criança e efeitos de ruptura (ECA25/28/19§3). Art50§13II exige parente com afinidade e afetividade, não dispensa geral para todos os parentes. Candidato não cadastrado domiciliado no Brasil precisa enquadrar-se em uma hipótese do§13 e demonstrar requisitos no§14; não aplicar simultaneamente todos os incisos. Art42§1 veda adoção por ascendentes e irmãos como regra: não pedir adoção por avós indistintamente; alegada exceção jurisprudencial exige pesquisa específica e fatos extraordinários. Art19§3 refere-se à preferência de manutenção/reintegração, não é o dispositivo de oitiva; usar28 e100XI–XII com proteção adequada. REsp2136411/PR ilustra prioridade familiar relativa em situação concreta; não autoriza nova ruptura automática nem burla do cadastro.

4. VIA E PRAZOS. Para erro cadastral, avaliar requerimento ao juízo responsável e canal administrativo competente; pedido de providências/correição não substitui recurso judicial nem reabre prazo. Para ato jurisdicional, examinar recurso próprio, legitimidade e regime ECA198/152 e CPC subsidiário, sem aplicar120dias a agravo. Mandado de segurança exige direito líquido e certo/prova pré-constituída, autoridade coatora, competência e requisitos da Lei12016; art5 e Súmulas267/268STF afastam uso ordinário como sucedâneo recursal ou contra trânsito em julgado. Exceção por teratologia/ilegalidade manifesta demanda demonstração e jurisprudência pertinente, não basta rotular decisão injusta. Art23 prevê120dias da ciência do ato quando MS for cabível; identificar data e não supor renovação do prazo por pedidos administrativos. Não presumir sempre TJ nem pedir indenização pelo próprio rito mandamental; pretensão reparatória exige via e pressupostos próprios.

5. SIGILO E CONTRADITÓRIO. Representar interessado não dá acesso irrestrito ao SNA ou a processos de adoção de terceiros. Fundamentar acesso necessário, legitimidade e sigilo, pedir certidão/informação anonimizada quando suficiente e decisão judicial sobre restrições. A base genérica de direito de petição não elimina proteção de dados. Não expor identidade de adotandos nem procurar famílias adversárias. Integrar interessados juridicamente afetados conforme via escolhida e garantir MP/representação/curadoria quando devidos, sem usar a criança como objeto de disputa entre adultos.

6. PEDIDOS PROPORCIONAIS. Requerer esclarecimento e motivação, correção comprovada, reavaliação regular ou restabelecimento juridicamente admissível, com prova e contraditório. Dever de motivação deve ser fundado em normas processuais/constitucionais pertinentes, não no art11LINDB que trata de outro assunto. Tutela urgente exige risco concreto e avaliação de dano à criança: não pedir suspensão da entrega, retirada de lar ou guarda ao impugnante como reflexo automático da irregularidade cadastral. Considerar vínculos existentes e alternativa menos lesiva. Pedido de adoção requer procedimento e requisitos próprios, não mero subsidiário de contestação da lista.

ENTREGA. Quadro do ato, autoridade, legitimidade, documentos, prazo e via; minuta com fatos comprovados e pedidos individualizados, fontes atuais e limites locais/sistêmicos/jurisprudenciais. Não prometer adoção, posição, acesso ou reversão. Se faltarem documentos ou regra operacional vigente, marcar pendência sem afirmar preterição ilícita.

## Dicas

• SNA substituiu CNA; habilitação e tempo de fila não asseguram criança específica.
• Família extensa não prevalece sempre; art50§13II exige vínculos e§14 mantém requisitos, com vedação geral do42§1.
• Suspensão, inativação e exclusão têm causas diferentes;3recusas injustificadas ensejam reavaliação.
• MS não substitui automaticamente agravo.120dias é prazo do MS cabível, não de qualquer impugnação.
• Respeite sigilo do SNA e processos de terceiros. Corrigir cadastro não autoriza retirada automática da criança de família já vinculada.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100048 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
