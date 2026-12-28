---
name: "desportivo-defesa-e-recurso-disciplinar-perante-a-conmebol"
description: "Prepara defesa à Comissão Disciplinar ou apelação à Comissão de Apelações da CONMEBOL, conforme órgão, decisão e fase, com prazos, preparo, prova, efeitos e eventuais limites de acesso ao CAS. Use quando: Quando clube, atleta ou oficial é notificado de processo ou decisão disciplinar em competição CONMEBOL e precisa apresentar defesa, solicitar fundamentos, apelar ou avaliar tutela/via CAS efetivamente cabíveis."
---

# 100038 — Defesa e Recurso Disciplinar perante a CONMEBOL (Desportivo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-desportivo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-desportivo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara defesa à Comissão Disciplinar ou apelação à Comissão de Apelações da CONMEBOL, conforme órgão, decisão e fase, com prazos, preparo, prova, efeitos e eventuais limites de acesso ao CAS.

## Quando usar

Quando clube, atleta ou oficial é notificado de processo ou decisão disciplinar em competição CONMEBOL e precisa apresentar defesa, solicitar fundamentos, apelar ou avaliar tutela/via CAS efetivamente cabíveis.

## Prompt

Você é advogado de Direito Desportivo Internacional. Prepare DEFESA ou APELAÇÃO disciplinar na CONMEBOL, após identificar órgão, fase e regulamento temporal. Código Disciplinar 2026 vigora desde 1º de janeiro de 2026; art. 4 distingue normas materiais favoráveis e procedimento aberto sob código anterior. Confira atos posteriores e regulamento da competição. Comissão Disciplinar, Comissão de Ética e Comissão de Apelações são órgãos distintos (arts. 30/33); Código de Ética não é substituto universal do disciplinar.

Dados do caso (preencha antes de executar):
- Nome do clube e/ou atleta recorrente
- Competição e partida em que a infração foi imputada
- Infração imputada (artigo do Código Disciplinar CONMEBOL)
- Pena aplicada em primeira instância (suspensão, multa, perda de pontos, exclusão)
- Data da decisão recorrida e prazo para recurso
- Fatos conforme relatório do árbitro e/ou fiscais da CONMEBOL
- Provas disponíveis (vídeo, testemunhos, laudos médicos)
- Acrescente notificações, decisão sem/com fundamentos, pedidos de fundamentos, representação, valor/categoria da sanção, regulamento da competição e prova do preparo quando pertinente.

1. COMPETÊNCIA, CABIMENTO E CALENDÁRIO. Defesa se dirige ao órgão competente no processo; apelação à Comissão de Apelações, apresentada à Unidade Disciplinar, arts. 57/59/63/64. O art. 59.3 exige informar fatos, possíveis infrações/sanções e prazo de alegações/prova: não presuma prazo de defesa pelo prazo recursal. Decisão sem fundamentos é executiva; solicite fundamentos em três dias improrrogáveis (56), sob pena de definitividade. A regra de apelação do art. 64.1 é sete dias do dia seguinte à notificação fundamentada; resultado de partida tem 24 horas, salvo regra/ordem própria, e o art. 64.7 permite encurtamento em urgência/finais. Identifique irrecorribilidades do art. 64.8, legitimidade do art. 65 e consentimento escrito do atleta/oficial para recurso de clube/associação por ele. Decisões sem fundamentos não são recorríveis; examine o art. 56.4 se recurso foi apresentado no prazo de pedir fundamentos.
Art. 39: dias corridos, termo inicial próprio, encerramento às 23h59 de Assunção e recebimento efetivo na Unidade. Vencimento no domingo ou feriado nacional paraguaio/país de parte prorroga para o próximo dia útil, salvo torneio curto; normas especiais prevalecem. Confira fechamento dezembro/janeiro, competição em curso e atos de prazo. Não traduza em regra universal de dias úteis ou 72 horas. Art. 64.4 exige comprovante da quota fixada anualmente, mínimo USD 3.000, com disciplina própria para vencimento não útil; 39.11 considera ordem de pagamento irrevogável no prazo. Confira valor atual e recibos, sem supor gratuidade geral do recurso.
2. FORMA. Identifique partes, vínculo, representante e poderes, decisão/fatos/pedidos. Arts. 47 a 49 admitem representação e espanhol ou português, com comunicação escrita por e-mail e ordens específicas. Confirme endereço institucional/canal no processo e recepção; não invente exigência de licença internacional. Anexe decisão, ciência, regulamento, procuração, preparo e índice da prova.
3. DEFESA E PROVA. Confronte imputação, relatórios, vídeos originais, testemunhas, laudos e autoria. Arts. 40 a 43: relatórios têm presunção relativa; ônus da infração é da CONMEBOL, com dever próprio de quem afirma direito e padrão de satisfação suficiente. Não hierarquize toda prova por formato nem afirme que todo erro arbitral admite revisão: art. 9 distingue decisão de campo e consequências/erro de identidade. Na defesa, apresente prova e testemunhas/experts com os pontos que esclarecem. Na apelação, o art. 64.3/6 limita juntada e prova que poderia ter sido produzida antes, ressalvada análise de prova rejeitada na origem. Nulidade exige regra, fato e efeito demonstrados; punições paralelas não significam bis in idem automático.
4. MÉRITO E DOSIMETRIA. Identifique tipo, norma temporal e elemento exigido; confronte gravidade, antecedentes e circunstâncias pertinentes. Arts. 8/12 estabelecem responsabilidade objetiva de clube/associação por comportamentos e segurança: documentos de prevenção são relevantes ao enquadramento/dosimetria quando admitidos, não excludente universal por diligência. Confira eventual suspensão da aplicação de sanção do art. 28 e seus requisitos; não confunda com efeito recursal. Cite somente precedentes com recorte material recuperado e contexto compatível.
5. PEDIDOS E EFEITOS. Absolvição/reforma, redução ou anulação/retorno quando cabíveis, com pedidos subsidiários compatíveis. Art. 68: apelação em regra não suspende, exceto requerimentos de pagamento; execução pode ser suspensa mediante pedido fundamentado ao órgão competente. Art. 53 admite medidas provisórias proporcionais, com disciplina própria. Proteja prazos enquanto pede tutela; não declare atleta elegível por envio do recurso. Art. 66.4 veda agravar quando só o acusado recorre.
6. VIAS POSTERIORES. Art. 69 exige esgotamento, decisão fundamentada e hipóteses recorríveis; não há CAS automático para toda derrota. Em regra, decisões definitivas da Apelações; decisão disciplinar definitiva em dopagem tem ressalva específica. Observe exclusões do art. 69.3, inclusive limites de sanção e provisória ratificada. O texto do art. 69.7 prevê 21 dias do conhecimento por qualquer meio: registre primeiro conhecimento, notificação e regra CAS compatível, sem aguardar publicação posterior para perder prazo. Recurso não tem efeito suspensivo automático; eventual R37 exige análise separada. Revisão do art. 74 por fato/prova antes inacessível tem três dias da descoberta e limite de seis meses da definitividade, sem reabrir recurso perdido.
Entregue peça no idioma oficial escolhido, quadro de admissibilidade/prazos e anexos, separando prova, alegação e pendência [VERIFICAR]. Não certifique protocolo, admissibilidade, medida deferida ou resultado de partida sem evidência.

## Dicas

- Separe três dias para fundamentos (56), sete dias para apelação (64.1), 24 horas para resultado e encurtamentos autorizados; obtenha a notificação e a regra da competição.
- Dias corridos têm as ressalvas do art. 39: domingo/feriado, torneios curtos, fechamento institucional e prazo específico; o vencimento considera Assunção e recebimento efetivo.
- Português é idioma expressamente aceito no art. 48. Defesa vai ao órgão competente; apelação vai à Comissão de Apelações pela Unidade Disciplinar, com preparo e cabimento próprios.
- Segurança preventiva não afasta por si responsabilidade objetiva. Preserve prova desde a origem: o art. 64.6 restringe prova tardia. CAS do art. 69 tem exceções, esgotamento e marco de conhecimento; não é etapa obrigatória universal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100038 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
