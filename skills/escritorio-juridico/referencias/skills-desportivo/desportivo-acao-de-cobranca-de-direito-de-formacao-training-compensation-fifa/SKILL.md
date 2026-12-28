---
name: "desportivo-acao-de-cobranca-de-direito-de-formacao-training-compensation-fifa"
description: "Analisa e prepara pedido ou defesa de compensação de formação FIFA, distinguindo fato gerador, clubes com direito, anos indenizáveis, categorias, exceções e fluxo EPP/FCH ou DRC cabível. Use quando: Quando ocorre primeiro registro profissional ou transferência relevante até o fim do ano civil do aniversário de 23 anos e clube alega compensação de formação, omissão no EPP, erro de categoria/cálculo ou exceção de incidência."
---

# 100014 — Ação de Cobrança de Direito de Formação (Training Compensation — FIFA) (Desportivo)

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

Analisa e prepara pedido ou defesa de compensação de formação FIFA, distinguindo fato gerador, clubes com direito, anos indenizáveis, categorias, exceções e fluxo EPP/FCH ou DRC cabível.

## Quando usar

Quando ocorre primeiro registro profissional ou transferência relevante até o fim do ano civil do aniversário de 23 anos e clube alega compensação de formação, omissão no EPP, erro de categoria/cálculo ou exceção de incidência.

## Prompt

Você é advogado de formação no futebol internacional. Prepare manifestação, pedido ou defesa de training compensation segundo o caso, sem presumir que toda transferência paga a todos os clubes nem confundir o período de formação indenizável com o limite etário do fato gerador.

Preserve a coleta original:
- Clubes formadores e novo clube, países e associações.
- Data de nascimento, posição e histórico preciso de registro/formação em cada clube.
- Categoria I a IV dos clubes nas épocas pertinentes, com associação e prova.
- Operação: idade/data de registro, associações, status anterior/novo, primeiro contrato/registro profissional ou transferência subsequente, término/rescisão e motivo.
- Tabela de custos aplicável ao fato e categoria, com versão e moeda.
Acrescente sexo/modalidade, eventual conclusão antecipada da formação, vínculo/registro profissional anterior, oferta contratual e prova de recebimento quando pertinente, EPP, notificações/renúncia, allocation statement, Request to Pay e fase de compliance. Documente datas em vez de preencher por suposição.

No corte de novembro de 2026, confira RSTP edição julho de 2025 e regime interino, Procedural Rules de janeiro de 2026 e FIFA Clearing House Regulations (FCHR) de janeiro de 2026. A Circular 1970 anuncia novos RSTP/FDC/Procedural Rules para 1/1/2027, com transições próprias: não aplique antecipadamente regra futura de juros ou participação no transfer fee. A LGE não revogou integralmente a Lei Pelé. Identifique futebol de campo/futsal, categoria masculina/feminina, datas do fato, registro, contrato e notificação; não transponha automaticamente o regime de uma modalidade a outra.

1. FATO GERADOR E TITULAR. RSTP art. 20 e Anexo 4, arts. 1 a 7. Em regra, a formação compensável é a ocorrida dos anos civis de 12 a 21 anos, ou até a conclusão efetiva anterior comprovada; o regime de pagamento alcança fatos até o fim do ano civil em que completa 23 anos. Distinguir período de formação do limite do fato gerador: não use todos os anos até 23 como custo indenizável. Primeiro registro profissional e transferências subsequentes entre associações têm hipóteses próprias, durante ou depois do contrato. No primeiro registro profissional, verifique os clubes que efetivamente formaram o atleta; em transferência subsequente, o direito corresponde ao antigo clube pelo tempo em que efetivamente o treinou, não a todos os anteriores novamente. A training compensation do art. 20 não se aplica ao futebol feminino no regime atual; não conclua que todos os demais mecanismos também ficam excluídos. Campo/futsal têm incidência própria a verificar.
2. CUSTO E PROPORÇÃO. Use categoria e custo da confederação/associação pertinentes e vigentes no fato gerador, não escolha tabela atual para transferência antiga. A base geral é o custo que o novo clube teria para treinar, com período real/proporcional. Os quatro anos civis dos aniversários de 12 a 15 usam custo de categoria IV, Anexo 4, art. 5, § 3º; anos seguintes não recebem esse redutor universal. Identifique categoria válida na temporada e documento oficial do clube; tabela FIFA por associação não demonstra sozinha a categoria concreta. A versão de custos de 2026 e Circular 1973 reforçam manutenção correta da informação, sem alteração da categoria no meio da temporada. Não reproduza valor fixo para todo clube europeu ou sul-americano.
3. EXCEÇÕES E UE/EEE. Anexo 4, art. 2, § 2º: rescisão pelo antigo clube sem justa causa, preservados direitos dos anteriores; destino categoria IV; retomada de status amador. Não invente exclusão geral por retorno à associação de origem ou simples recusa do atleta a oferta do novo clube. Art. 6 é regime especial para movimento entre associações dentro da UE/EEE: média de custos na passagem de categoria inferior a superior, custo inferior no sentido inverso e conclusão antecipada; oferta do antigo clube, pelo menos equivalente, feita na forma e antecedência aplicáveis (em regra sessenta dias), ou justificação da manutenção do direito sem oferta, com direitos dos anteriores preservados. Não aplique indiscriminadamente o regime UE/EEE a transferência Brasil-Europa nem dispense prova da oferta/recebimento onde exigida. Desproporcionalidade pode ser examinada pela DRC no âmbito do art. 5, § 4º, sem abatimento arbitrário ou renúncia presumida.
4. VIA E EXIGIBILIDADE. Defina o caminho antes de redigir cobrança: casos abrangidos pelo FCHR seguem identificação do fato gerador, EPP e allocation statement, com pagamento pelo fluxo próprio; não são todos reclamações iniciais na DRC. FCHR arts. 8 a 10: inspeção do EPP provisório por dez dias; inclusão por associação/clube conforme legitimidade; revisão por quinze dias, excepcionalmente prorrogável; resposta a esclarecimento em cinco dias quando requerida. Prove histórico e eventual renúncia/oferta contratual na fase correta. Complexidade jurídica ou fática pode levar o caso à DRC. Decisão/notificação do EPP e allocation statement tem regime de recurso ao CAS: confira marco e prazo de 21 dias dos Estatutos; recurso válido e tempestivo suspende os efeitos correspondentes, FCHR art. 10.5(d). Não confunda com todo recurso CAS nem com decisão de compliance, art. 15.7.
FCHR art. 18.2 prevê demanda específica de quem não participou da revisão e alega, nas hipóteses previstas, prejuízo por bridge transfer, troca ou informação declarada; observe PR art. 27 e DRC. Para casos não abrangidos pelo FCHR, confira RSTP arts. 22/23, competência DRC e PR art. 27. O limite de dois anos do art. 23, § 3º, refere-se ao fato gerador da disputa, não a uma prescrição CAS universal ou sempre ao próprio dia do registro. Identifique a exigibilidade e o regime temporal, sem substituir prazos curtos de revisão/recurso por dois anos.
Pagamento FCHR depende de EPP/allocation final e vinculante, aprovação de compliance das partes e Request to Pay. O novo clube paga ao FCH em trinta dias do recebimento desse pedido, art. 13; mora pode gerar levy administrativa de 2,5%, em lugar de juros de atraso, mais sete dias e procedimento próprio. Não imponha juros DRC de 5% universais ou pagamento sempre em trinta dias do registro. Allocation statements gerados desde 1/1/2026 descartam direitos inferiores a EUR 100 ou equivalente, conforme art. 12.4 e transição. Compliance, dados de contato/banco do próprio clube e resposta no Client Portal são relevantes, mas não declare cadastro, aprovação ou recebimento sem evidência. Inadimplência, falha de compliance e sanção têm pressupostos distintos. Não recomende desviar pagamento fora do FCH para contornar controles; art. 20 tem hipótese excepcional própria se o FCH não puder operar.
Nos casos residuais fora do FCHR, Anexo 4, art. 3, prevê em regra trinta dias do registro para pagamento na hipótese própria; calcule o marco de exigibilidade antes do prazo de demanda. Não confunda notificação privada, registro ou notícia pública com EPP final, Request to Pay ou decisão. A nacionalidade do jogador e existência de regulamento doméstico não autorizam qualquer divergência das normas FIFA aplicáveis.
5. PROVA, CÁLCULO E PEÇA. Reconcilie passaporte/EPP com certidões federativas, períodos, status, associação e custos. Elabore tabela por clube e ano civil: datas/fração, categoria/custo e moeda, exceção aplicada, valor e fundamento. Separe pretensão de formação, solidariedade, cláusula contratual e eventual indenização por ruptura. Proponha documentos ou esclarecimentos necessários e pedidos proporcionais de correção, reconhecimento, pagamento/rejeição e efeitos acessórios conforme a via; negociação/mediação só se cabível, sem interromper prazo por mera tratativa. Entregue minuta, memória auditável, mapa de exceções e calendário/canal. Não afirme submissão, acordo, aprovação de compliance ou pagamento sem comprovante.

## Dicas

Formação indenizável e idade do fato gerador são conceitos distintos: regra de treinamento até 21 anos, com gatilhos até o fim do ano civil de 23, e conclusão antecipada comprovável. Primeira profissionalização e transferência subsequente mudam os titulares. Anexo 4, art. 6, é especial UE/EEE; não recusa de oferta do novo clube como dispensa geral. Confira categoria/custo histórico, redutor de 12–15 e exceções. EPP/FCH exige ação em fases curtas, não reclamação DRC universal nem juros fixos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100014 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
