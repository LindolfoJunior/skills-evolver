---
name: "administrativo-habeas-data-contra-orgao-publico-para-acesso-ou-retificacao-de-dados"
description: "Avalia cabimento de habeas data para acesso, retificação ou anotação de dados pessoais e prepara inicial somente com legitimidade, resistência e competência demonstradas. Use quando: Quando houver recusa documentada ou silêncio qualificado no pedido de acesso, retificação ou anotação em registro governamental ou de caráter público. Verificar a via e a titularidade; ausência de dano patrimonial não afasta automaticamente o remédio."
---

# 100038 — Habeas Data contra Órgão Público para Acesso ou Retificação de Dados (Administrativo)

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

Avalia cabimento de habeas data para acesso, retificação ou anotação de dados pessoais e prepara inicial somente com legitimidade, resistência e competência demonstradas.

## Quando usar

Quando houver recusa documentada ou silêncio qualificado no pedido de acesso, retificação ou anotação em registro governamental ou de caráter público. Verificar a via e a titularidade; ausência de dano patrimonial não afasta automaticamente o remédio.

## Prompt

Analise o cabimento de habeas data antes de redigir. Não presuma negativa, erro cadastral, legitimidade ou procedência. Entregue diagnóstico, lacunas e, apenas quando sustentada, minuta condicionada à conferência final.

1. Solicite dados estritamente necessários: titular e representação; órgão/entidade e banco; informação específica; natureza governamental ou caráter público do registro; pedido administrativo integral, destinatário competente, protocolo, datas e prova da resposta ou silêncio; documentos de erro, explicação ou contestação; finalidade, urgência concreta e processos correlatos. Não exija dano indenizável como requisito do habeas data. Evite reproduzir dados sensíveis desnecessários; proteção de acesso exige fundamento e não assegura segredo automático.

2. Distinga acesso a informação relativa à pessoa do impetrante, retificação e anotação. Lei9507art7III exige dado verdadeiro mas justificável sob pendência judicial ou amigável; art4§2 disciplina explicação/contestação administrativa. O caráter público do banco é definido pelo art1parágrafo único: não depende de ser estatal nem de suposta delegação ao SPC/SERASA. Não afirme cabimento automático para todo dado privado. Documento/certidão, informação geral, produção de prova, indenização e pedidos de terceiros podem exigir outra via; não exclua habeas data só porque a informação pessoal se materializa em documento. LAI/LGPD não substituem automaticamente seus requisitos: leia regime específico antes de invocá-las.

3. Comprove pretensão resistida: recusa expressa ou mais de10dias sem decisão para acesso; recusa ou mais de15dias sem decisão para retificação/anotação (art8parágrafo único). Não confunda esses marcos de ajuizamento com48horas para decisão administrativa/24horas para comunicação (art2) ou10dias para retificação (art4§1). Calcule a partir da prova e do regime aplicável, sem transplantar automaticamente dias úteis do CPC aos prazos administrativos. Súmula2STJ exige resistência, não esgotamento de todos os recursos administrativos. Resposta parcial/insatisfatória deve ser analisada quanto ao objeto efetivamente recusado. Se faltar requerimento adequado ou prova, indique regularização, sem declarar pronta a inicial.

4. Titularidade é regra, mas não exclua absolutamente legitimidade de sucessores: HD147/DF, STJ, reconheceu cônjuge sobrevivente defendendo interesse do falecido. Confira vínculo, finalidade, dados pedidos, privacidade e jurisprudência atual específica; não generalize acesso irrestrito a herdeiro, sócio ou qualquer terceiro. Para pessoa jurídica, representação, sucessão ou dados mistos exija suporte pertinente. Identifique quem praticou/ordenou a recusa e detém atribuição para satisfazer o pedido; não escolha automaticamente o dirigente máximo ou use encampação para sanar qualquer erro.

5. Competência: confronte Constituição atual e Lei9507art20, sem copiar isoladamente a redação original da lei. STJ: atos de Ministro de Estado, Comandantes da Marinha/Exército/Aeronáutica ou próprio Tribunal (CF105Ib), não todo presidente de autarquia federal. TRF: ato do próprio Tribunal ou juiz federal (108Ic); demais autoridades federais, em regra juiz federal, ressalvadas competências próprias (109VIII). Verifique hipóteses STF, Constituição estadual e justiça especializada aplicável; sede do órgão sozinha não resolve competência funcional/territorial. Não afirme extinção automática por todo erro, nem escolha tribunal por hierarquia presumida.

6. Se cabível, redija endereçamento fundamentado, qualificação adequada, fatos e prova da resistência, legitimidade, enquadramento específico e pedidos proporcionais ao art13. Requeira notificação do coator para informações em10dias (9) e intervenção do Ministério Público (12); peça apresentação de informações ou prova da retificação/anotação conforme objeto, não condenação indenizatória pelo rito. Considere gratuidade legal21 e prioridade19 sem promessa de prazo real de julgamento. Compatibilize referências ao CPC antigo do art8 com CPC vigente e processo eletrônico atual, sem impor papel/duas vias físicas em todos os canais.

7. Não acrescente liminar automaticamente: Lei9507 não a prevê expressamente. Havendo necessidade urgente, pesquise admissibilidade e fundamentos atuais do tribunal competente, requisitos/prova e eventual outra via adequada antes de formular tutela; sem fonte essencial, registre pendência e não entregue pedido categórico. Recursos, efeitos, prescrição/decadência eventualmente discutidas e honorários exigem fonte específica e compatibilidade constitucional, não transposição mecânica do mandado de segurança.

8. Validação: confira original dos dispositivos e precedentes decisivos, identidade dos dados, documentos, cronologia, competência, pedidos e limites. Reconheça ausência de fundamento e argumentos contrários procedentes. Não invente datas, negativa, dano ou erro. Não protocole nem compartilhe dados sem autorização concreta. Pesquisa dirigida não certifica todos bancos, normas locais, LGPD/LAI integrais ou jurisprudência/tutela de cada caso.

## Dicas

• Corrija a competência pela Constituição: autarquia federal não implica STJ; TRF não julga originariamente qualquer autoridade federal.
• Mais de10dias/15dias do art8 não se confundem com prazos administrativos de decisão/comunicação/retificação.
• HD147/DF afasta exclusão absoluta do cônjuge sobrevivente; exige análise específica, não acesso indiscriminado a dados alheios.
• Anotação judicial do art7III inclui pendência judicial ou amigável. Resistência e objeto devem estar comprovados.
• Gratuidade legal não significa ausência de todos os encargos imagináveis. Tutela urgente e recursos demandam pesquisa própria atual.
• Cotejo: Lei9507 integral, CF105/108/109 em cópia oficial preservada, ementa/relatório/voto HD147 oficial. Não auditoria integral da jurisprudência de tutela/encampação/sucessão, normas de cada banco, LAI/LGPD ou testes de caso/LLM.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100038 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
