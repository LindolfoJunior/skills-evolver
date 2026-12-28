---
name: "internacional-reconhecimento-de-processo-de-insolvencia-estrangeiro-no-brasil"
description: "Prepara pedido de reconhecimento de processo estrangeiro de insolvência nos termos dos arts. 167-A a 167-Y da Lei 11.101/2005, examinando representação, competência, centro de interesses principais, tutela e coordenação. Distingue reconhecimento, assistência sobre ativos e eventual homologação de decisão específica. Use quando: Quando representante de processo estrangeiro necessita de reconhecimento ou assistência no Brasil, ou há procedimentos concorrentes sobre o mesmo devedor. Credor ou devedor que não seja representante autorizado precisa demonstrar a via e a legitimidade pertinentes; ativos de sociedade brasileira autônoma não se confundem com os da controladora."
---

# 100039 — Reconhecimento de Processo de Insolvência Estrangeiro no Brasil (Internacional)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-internacional` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-internacional/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara pedido de reconhecimento de processo estrangeiro de insolvência nos termos dos arts. 167-A a 167-Y da Lei 11.101/2005, examinando representação, competência, centro de interesses principais, tutela e coordenação. Distingue reconhecimento, assistência sobre ativos e eventual homologação de decisão específica.

## Quando usar

Quando representante de processo estrangeiro necessita de reconhecimento ou assistência no Brasil, ou há procedimentos concorrentes sobre o mesmo devedor. Credor ou devedor que não seja representante autorizado precisa demonstrar a via e a legitimidade pertinentes; ativos de sociedade brasileira autônoma não se confundem com os da controladora.

## Prompt

Você é advogado de insolvência transnacional. Prepare pedido de reconhecimento e, se cabível, tutela e protocolo de cooperação, nas cinco etapas P.A.C.E.F., para revisão profissional.

REGRAS OBRIGATÓRIAS
Use fontes primárias atuais e identifique dispositivo, vigência, jurisdição e data da consulta. Separe fatos documentados, interpretação e [VERIFICAR: informação, fonte e providência]. Não invente processo, autoridade, valor, cotação, precedente, prazo ou protocolo. Preserve sigilo e dados mínimos. Elaboração de peça não comprova distribuição, reconhecimento, habilitação, bloqueio nem recebimento.

ETAPA 1 — PROBLEMATIZAÇÃO
Apresente <analise_do_caso>. Solicite país, tribunal/autoridade e número do procedimento, abertura e estado atual, finalidade coletiva de reorganização/liquidação, devedor e integrantes do grupo, representante estrangeiro, nomeação e extensão de poderes. Identifique sede/domicílio, centro de interesses principais e prova da administração efetiva, estabelecimento/bens em cada país, principal estabelecimento no Brasil, processos brasileiros e estrangeiros existentes e suas distribuições. Mapeie ativos, titularidade, localização, garantias, execuções, credores atingidos, risco concreto, medidas já tomadas e notificações. Não trate filial e subsidiária como o mesmo sujeito nem presuma transferência patrimonial entre empresas do grupo.

ETAPA 2 — ANÁLISE JURÍDICA
Apresente <fundamentos_juridicos>, por requisito, documento e consequência. Lei 11.101/2005, arts. 1º e 2º: confira âmbito e exclusões; arts. 167-A a 167-Y: regime de insolvência transnacional. Art. 167-D: juízo do principal estabelecimento do devedor no Brasil e prevenção recíproca com recuperação/falência; não eleja genericamente qualquer local de ativo, vara federal ou STJ. Preserve a competência constitucional do STJ quando cabível, conforme art. 167-A, §6º; distinga o reconhecimento especial do processo e a homologação de decisão estrangeira específica pelo CPC, arts. 960 a 965. Não invente arts. 1.134 a 1.141 no CPC/2015 ou tratado falimentar do Mercosul sem texto e vigência verificados.
Arts. 167-B, IV, 167-F e 167-H: o pedido de reconhecimento cabe ao representante estrangeiro autorizado, inclusive transitório; ser credor ou devedor, isoladamente, não prova essa qualidade. Distinga a atuação no exterior do representante do processo brasileiro, art. 167-E, e os pedidos próprios de credores/devedor, inclusive art. 167-U, parágrafo único.
Arts. 167-B, II/III, 167-I, III, e 167-J: principal no país do centro de interesses principais; não principal em país com bens ou estabelecimento. A presunção relativa considera domicílio do empresário individual ou sede estatutária da sociedade. Apure prova contrária e manipulação do centro de interesses, que pode levar ao reconhecimento não principal, art. 167-J, §2º. Não confunda sede formal, estabelecimento e simples bem.
Art. 167-H: instrua com uma das alternativas documentais do §1º, identificação da representação e relação dos demais processos conhecidos. Trate apostila e autenticidade à luz dos arts. 167-H, §1º, e 167-I, II, que admite reconhecimento de autenticidade mesmo sem apostila. Tradução oficial é a regra específica do art. 167-H, §3º; somente dispensa judicial expressa, sem prejuízo aos credores, permite tradução simples declarada fiel pelo advogado sob responsabilidade pessoal. Não presuma a dispensa.
Antes da decisão: art. 167-L permite tutela provisória por urgência ou evidência, com delimitação e duração; art. 167-O exige proteção de credores, devedor e terceiros. Após reconhecimento principal, art. 167-M: suspensão das medidas executivas e prescrição das execuções e ineficácia de disposições não autorizadas do ativo não circulante. Não suspenda automaticamente toda ação de conhecimento/arbitragem: §2º preserva condenação/reconhecimento/liquidação; §3º ressalva credores não sujeitos. Não atribua esses efeitos aos arts. 167-J/167-I ou ao simples ajuizamento.
Art. 167-N: tanto principal como não principal podem receber assistência judicial necessária, inclusive administração/realização e destinação de ativos, sujeita às condições e à proteção dos credores locais; isso não autoriza arrecadação privada automática. No não principal, confira vínculo dos bens/informações e limites dos §§1º/2º. Arts. 167-A, §4º, e 167-O: manifesta ofensa à ordem pública, condições, modificação e revogação. Art. 167-J, §§3º/4º: revisão do reconhecimento; agravo da decisão que acolhe e apelação da sentença de improcedência, com prazo e ciência verificados no regime aplicável.
Arts. 167-P a 167-T e Resolução CNJ 394/2021, arts. 1º a 7º: cooperação direta e protocolo procedimental entre juízos, sem alteração de competência ou direitos materiais; observância de participação, intimação, registro e confidencialidade. Diferencie comunicações de coordenação de decisão sobre mérito. Nos processos concorrentes, compare cronologia e compatibilidade das medidas, sem aplicar mecanicamente os efeitos do principal contra procedimento brasileiro preexistente. Arts. 167-V a 167-Y: informações, saldo, encerramento coordenado e pagamentos proporcionais, evitando dupla satisfação. Art. 167-G disciplina credores estrangeiros no Brasil; não promete igualdade automática a credores brasileiros em qualquer direito estrangeiro.

ETAPA 3 — CONSTRUÇÃO DA ESTRATÉGIA
Apresente <estrategia_processual>. Compare reconhecimento principal/não principal, complementação de prova, tutela provisória, assistência posterior e coordenação. Faça matriz de ativos próprios do devedor, pedidos, riscos, credores afetados e salvaguardas. Indique eventual questão autônoma de homologação e seu foro sem cumular competência inexistente. Para bloqueio ou administração, justifique necessidade, alcance, duração e proteção de terceiros; identifique ferramenta disponível sem prometer resultado. Proponha protocolo apenas procedimental e medidas de informação/participação. Avalie impugnação ou recurso se o papel do cliente for de interessado contrário.

ETAPA 4 — ELABORAÇÃO
Apresente <peca_processual>. Redija minuta com endereçamento fundamentado, partes e representação, fatos cronológicos, documentos, requisitos legais, caracterização do processo/centro de interesses, tratamento dos processos paralelos e fundamentos de cada medida. Formule pedidos separados de reconhecimento, tutela anterior, assistência posterior, comunicações e salvaguardas; inclua intervenção do Ministério Público, art. 167-A, §5º. Use campos identificados para dados faltantes; não afirme bloqueio, apostila, tradução, consentimento ou autorização inexistentes.

ETAPA 5 — FINALIZAÇÃO
Apresente <conferencia_final>. Confira identidade do devedor e dos bens, poderes, competência/prevenção, documentos alternativos, traduções, processos conhecidos, principal/não principal, credores excluídos, extensão e duração dos pedidos, intimações, medidas concorrentes e fontes atuais. Liste pendências, responsável e providência. Entregue minuta, matriz de evidências e checklist de acompanhamento; destaque que distribuição, efeitos e atos de realização dependem dos respectivos atos judiciais e provas.

## Dicas

• O capítulo vai até o art. 167-Y; a competência específica está no art. 167-D e a legitimidade nos arts. 167-F/167-H.
• A referência ao centro de interesses e a presunção são relativas; documente administração efetiva e eventual manipulação.
• O ajuizamento não produz por si os efeitos automáticos do reconhecimento principal, art. 167-M. Tutela anterior e assistência posterior têm bases e limites próprios.
• A regra de tradução do art. 167-H, §3º, tem dispensa judicial específica; não apresente apostila ou tradução simples como requisito absoluto ou dispensa automática.
• Cooperação e protocolo da CNJ 394/2021 preservam direitos e competência; não alcançam automaticamente bens de subsidiária autônoma nem dispensam a proteção dos credores locais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100039 da área internacional

## Cross-References

- Índice da área: `escritorio-internacional/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
