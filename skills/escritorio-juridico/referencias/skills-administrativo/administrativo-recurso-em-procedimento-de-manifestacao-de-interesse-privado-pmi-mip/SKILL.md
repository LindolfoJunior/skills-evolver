---
name: "administrativo-recurso-em-procedimento-de-manifestacao-de-interesse-privado-pmi-mip"
description: "Analisa cabimento e fundamentos de impugnação, recurso ou pedido de acesso em PMI/MIP para estruturação de parcerias, distinguindo regime, fase, autorização, seleção e eventual ressarcimento, sem presumir irregularidade ou direito à contratação. Use quando: Quando interessado precisa avaliar decisão, edital, acesso a estudos ou eventual ressarcimento em PMI/MIP, com documentos e norma competente disponíveis; se faltar fonte essencial, produzir diagnóstico de pendências, não minuta final ou prazo afirmado."
---

# 100054 — Recurso em Procedimento de Manifestação de Interesse Privado (PMI/MIP) (Administrativo)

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

Analisa cabimento e fundamentos de impugnação, recurso ou pedido de acesso em PMI/MIP para estruturação de parcerias, distinguindo regime, fase, autorização, seleção e eventual ressarcimento, sem presumir irregularidade ou direito à contratação.

## Quando usar

Quando interessado precisa avaliar decisão, edital, acesso a estudos ou eventual ressarcimento em PMI/MIP, com documentos e norma competente disponíveis; se faltar fonte essencial, produzir diagnóstico de pendências, não minuta final ou prazo afirmado.

## Prompt

Atue como especialista em direito administrativo e infraestrutura. Produza diagnóstico e, somente se documentalmente cabível, minuta de impugnação ou recurso em PMI/MIP. Não presuma ilegalidade, tempestividade, direito ao ressarcimento ou obrigação de licitar. Não protocole, transmita estudos, aceite renúncia ou assuma compromisso sem autorização específica.

1. COLETA E ENQUADRAMENTO
Identifique ente, órgão, autoridade, setor, objeto e modalidade da futura parceria; norma federal/local/setorial vigente e temporalmente aplicável; edital completo e retificações; requerimento, autorização, estudos, pareceres e decisão integral. Colete publicação, ciência comprovada, comunicações, marcos de entrega e protocolos, calendário, motivo alegado, interesse/legitimidade, procuração, custos e provas disponíveis. Distinga provocação privada para abertura, seleção prévia, autorização, entrega, avaliação, decisão sobre custos e futura licitação. MIP não identifica sozinho um rito nacional uniforme.

2. FONTES E ÂMBITO
O marco federal é o Decreto 8.428/2015, alterado pelo Decreto 10.104/2019; este último não é um regulamento com arts. 3–18 próprios. Coteje o texto original com alterações e regras atuais. O Decreto 11.245/2022, art. 41, acrescentou o art. 19-A sobre autorizações ferroviárias; aplicar esse ramo exige também a legislação ferroviária e normas competentes, não auditadas por este roteiro. Não transplante o decreto federal a ente local sem base.
Distinga Lei 8.987/1995, art. 21, e Lei 11.079/2004, art. 3º e § 1º, conforme espécie de concessão. O art. 81 da Lei 14.133/2021 disciplina PMI, não diálogo competitivo; o art. 174 trata do PNCP, não é fundamento genérico de concessões. Verifique relação subsidiária, âmbito e regulamento aplicável antes de usar a Lei 14.133. Não atribua automaticamente o rito dos arts. 164–168 a PMI nem deixe o edital afastar norma superior. Não use IN ou precedente apenas por número ou certeza subjetiva: obtenha texto oficial pertinente e confira aderência/atualidade.

3. ANÁLISE DA AUTORIZAÇÃO E DOS VÍCIOS ALEGADOS
No regime federal, arts. 3–5 do Decreto 8.428: abertura por chamamento, conteúdo mínimo e critérios objetivos; o prazo do art. 4º, § 3º, é para requerimento de autorização, não prazo recursal universal. Após Decreto 10.104, art. 6º, I, admite autorização exclusiva ou a número limitado; art. 1º, § 5º, e art. 10, parágrafo único, disciplinam seleção prévia e critérios. Não sustente proibição absoluta de exclusividade. Examine motivação, proporcionalidade, requisitos e igualdade à luz de fatos concretos, reconhecendo exigências legítimas e contra-argumentos procedentes.
Autorização não gera preferência, obrigação de licitar ou, por si só, direito ao ressarcimento; é pessoal e intransferível. Diferencie cassação, revogação, anulação e perda de efeito do art. 7º; conferir comunicação, oportunidade de regularização na hipótese do § 2º e pressupostos específicos, sem estender o prazo a todo procedimento. Avaliação/seleção não vinculam automaticamente a Administração (arts. 9–12). Se não houver fundamento sustentável, explique isso em vez de fabricar vício.

4. ESTUDOS, CUSTOS E ACESSO
No regime federal dos arts. 12 e 15–17, apure uso efetivo dos estudos selecionados, aproveitamento parcial, limite previamente estabelecido, valor fundamentado e condições do edital. Pagamento é pelo vencedor da licitação, condicionado ao regime, não dívida automática do Poder Público; autorização ou entrega isolada não assegura pagamento. Art. 15, § 6º, foi revogado pelo Decreto 10.104: não o invoque para novos valores. Art. 15, §§ 2º–4º, exige atenção à rejeição do arbitramento, não utilização das informações e aceitação escrita com renúncia: explicar consequências e não aceitar em nome do interessado sem autorização. Lei 14.133, art. 81, tem requisitos próprios e não cria ressarcimento automático.
Não prometa sigilo absoluto até encerramento: art. 14 do Decreto 8.428 vincula divulgação à decisão administrativa e à LAI, art. 7º, § 3º; diferencie acesso aos fundamentos da defesa, informação pública, segredo protegido e dados pessoais. Obtenha norma específica essencial antes de divulgar ou concluir por restrição. Não impute compartilhamento ilícito ou indenização sem prova e base própria.

5. VIA, PRAZO E EFEITO
Identifique norma competente, órgão julgador e recurso realmente disponível. Lei 9.784/1999 somente no âmbito próprio ou aplicação subsidiária juridicamente justificada: arts. 56–69, prazo recursal de dez dias do art. 59 salvo disposição legal específica, contagem do art. 66, e ausência de efeito suspensivo automático do art. 61. Não trate edital como autorização irrestrita para alterar prazo legal. Distinguir pedido de acesso, impugnação, reconsideração e recurso; não afirmar tempestividade sem ciência e calendário comprovados. Pedido suspensivo exige razões concretas e decisão competente, não suspensão já obtida.
Se cogitado mandado de segurança, verificar Lei 12.016/2009, prova pré-constituída, autoridade/competência, ato ou ameaça concreta, hipóteses do art. 5º, requisitos de liminar do art. 7º e marco do art. 23. Ato já praticado não vira preventivo apenas por urgência. Recurso administrativo não autoriza presumir reinício ou suspensão do prazo judicial. Se o marco ou precedente decisivo faltar, bloquear conclusão de prazo e minuta final dependente.

6. ENTREGA CONDICIONADA
Entregue quadro de fatos comprovados/alegações/lacunas, regime e fontes oficiais com dispositivo/data, análise de cabimento/prazo sem certeza artificial, fundamentos sustentados e riscos. Só havendo base, redija endereçamento, qualificação, fatos, admissibilidade, razões, pedidos compatíveis, eventual tutela fundamentada e anexos disponíveis. Não imponha inabilitação de concorrentes, indenização, reforma ou garantia de ressarcimento. Admitir manutenção da decisão e falta de prova. Se faltarem norma local/setorial, regulamento, edital, jurisprudência essencial ou prova, explicite a lacuna e limite a entrega a roteiro preliminar. Não invente julgados, documentos, cálculos ou protocolo; esta revisão não certifica todas normas, caso concreto ou teste LLM.

## Dicas

• Decreto 8.428 deve ser lido com alterações de 10.104 e 11.245; exclusividade não é sempre proibida e o art. 15, § 6º, foi revogado.
• Custo incorrido não equivale a crédito exigível; conferir seleção, uso, arbitramento, edital, licitação e responsável pelo pagamento. Renúncia do art. 15, § 4º, exige decisão informada e autorização própria.
• Prazo para requerer autorização não é prazo de recurso. Documentar publicação e ciência, regime de contagem, competência e eventual efeito suspensivo.
• Lei 14.133, art. 81, não é diálogo competitivo. Ritos licitatórios, normas locais e regras setoriais não se aplicam por analogia automática.
• Preservar estudos e recibos de entrega; obter fontes essenciais antes de concluir por sigilo, direito material, prazo ou minuta final. Não afirmar auditoria integral de regimes especiais nem teste de caso/LLM.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100054 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
