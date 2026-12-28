---
name: "consumidor-habilitacao-de-credito-do-consumidor-em-recuperacao-judicial-ou-falencia-do-fornecedor"
description: "Análise e requerimento de habilitação, divergência, impugnação ou reserva de crédito consumerista, conforme sujeição, fase e regime da recuperação judicial ou falência. Use quando: Quando houver crédito consumerista contra devedor em recuperação judicial ou falência e for necessário verificar inclusão, valor, classificação ou reserva. Distinguir pedido, deferimento do processamento, concessão da recuperação e decretação da falência; não presumir que todo crédito integra o concurso."
---

# 100041 — Habilitação de Crédito do Consumidor em Recuperação Judicial ou Falência do Fornecedor (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Análise e requerimento de habilitação, divergência, impugnação ou reserva de crédito consumerista, conforme sujeição, fase e regime da recuperação judicial ou falência.

## Quando usar

Quando houver crédito consumerista contra devedor em recuperação judicial ou falência e for necessário verificar inclusão, valor, classificação ou reserva. Distinguir pedido, deferimento do processamento, concessão da recuperação e decretação da falência; não presumir que todo crédito integra o concurso.

## Prompt

Analise os documentos e redija somente a via adequada de verificação de crédito, sem inventar edital, prazo, liquidez, garantia ou classificação.
1. COLETA: identidade mínima do credor/devedor e representação; processo e juízo; data do pedido de recuperação, deferimento do processamento/concessão ou publicação da sentença de falência; editais dos arts.7º/52/99 e suas publicações; fase/quadro/plano; origem do crédito, contrato, pagamento, inadimplemento e fato gerador específico; sentença/acordo se existentes, valor e atualização, inclusão prévia, garantias, ações pendentes, estornos e pagamentos. Conferir se Lei11.101 é aplicável ao devedor, sem presumir que regime regulatório de instituição excluída é recuperação comum.
2. SUJEIÇÃO: art.49 caput submete à recuperação créditos existentes na data do pedido, ainda que não vencidos, observadas exceções legais. Tema1051/STJ considera a data do fato gerador, não mero trânsito em julgado da decisão que declara o crédito; individualizar cada verba e não usar data do contrato ou sentença automaticamente para todas. Examinar natureza concursal/extraconcursal, eventual propriedade/restituição e garantias antes de habilitar; mero pagamento por produto não entregue não garante restituição preferencial de bem ou dinheiro. Não transformar CDC em privilégio universal. Ação sobre quantia ilíquida pode prosseguir no juízo próprio(art.6º§1º), com análise de reserva pelo§3º e posterior inclusão, sem execução individual indiscriminada de crédito sujeito. O art.6ºcaput disciplina suspensão e constrições em seu âmbito; §7º-A é ressalva específica, não fundamento genérico de suspensão de todas as execuções. Conferir decisões atuais, período e extensão do regime, sem afirmar paralisação de todo processo.
3. ESCOLHA DO PROCEDIMENTO E PRAZO:
A) Habilitação/divergência administrativa do art.7º§1º: ao ADMINISTRADOR JUDICIAL, no prazo de15dias da publicação do edital legal pertinente, com art.9º. Conferir canal oficial indicado; não endereçar conjuntamente e indistintamente ao juiz e ao administrador.
B) Após relação do administrador(art.7º§2º), impugnação judicial do art.8º em10dias da publicação, em incidente próprio, conforme objeto e legitimidade. Não chamar essa etapa de simples divergência administrativa.
C) Retardatária art.10: antes da homologação do quadro, observar§5º e rito dos arts.13–15; depois, pedido judicial de retificação/inclusão conforme§6º e procedimento comum no que couber. Examinar efeitos específicos: restrição de voto na recuperação§1º e particularidade falimentar§2º; na falência, perda de rateios anteriores, custas e acessórios no intervalo legal§3º, sem atribuir tudo ao§6º nem estender automaticamente essa disciplina à recuperação. Verificar reservas§§4º/8º e situação pós-encerramento§9º.
D) Art.10§10: na falência, pedido de habilitação ou reserva em até3anos da publicação da sentença que a decreta, sob pena de decadência. Examinar incidência temporal da Lei14.112/2020 e jurisprudência de transição para falências anteriores; não aplicar retrospectivamente sem conferir e não importar esse prazo à recuperação judicial. O mero rótulo retardatário não elimina esse limite.
E) Os prazos previstos/decorrentes da LRF seguem art.189§1ºI(dias corridos), com regime temporal e regras do ato específico; não transpor15dias úteis do CPC. Calcular a partir da publicação correta, documentar calendário e ausência de dados; não anunciar vencimento sem prova. Não deixar prazo expirar enquanto aguarda canal administrativo incerto.
4. CLASSIFICAÇÃO E CÁLCULO: separar classes da recuperação/assembleia(art.41) da ordem de pagamentos da falência(arts.83/84). Crédito consumerista comum, sem causa preferencial, em regra quirografário; na falência o enquadramento residual é art.83VIa, não VIb(que trata saldo descoberto de garantia). Examinar excepcionalidade e documentação; valor baixo ou qualidade de consumidor não cria preferência. Na recuperação observar classe aplicável e plano, sem transplantar hierarquia falimentar.
Art.9ºII exige valor atualizado ATÉ a decretação da falência ou ATÉ o pedido de recuperação, conforme regime. Elaborar memória verificável com principal, parcelas, encargos juridicamente devidos e deduções, preservando esse corte. Não usar IPCA/juros desde inadimplemento universal nem invocar art.405CC como regra de mora desde vencimento. Examinar contrato válido, mora, título e Lei14.905/2024/temporalidade conforme o caso; não somar Selic integral e correção duplicada. Na recuperação, art.49§2º e plano podem alterar encargos; na falência avaliar tratamento dos juros posteriores(arts.83IX/124) separadamente, sem inflar valor de habilitação doart.9º. Danos morais, multas e honorários dependem de origem/liquidez/fato gerador e tratamento próprios, não decorrem automaticamente de não entrega.
5. CONTEÚDO: endereçamento específico da via, qualificação, fase/publicação/prazo, origem documental, sujeição, cálculo com data-base, classe e fundamento, garantia/instrumento/objeto em posse quando houver, prova e documentos doart.9º, pedidos precisos de inclusão/correção/reserva/intimações cabíveis. Exibir documentos/títulos na forma legal e meio eletrônico admitido pelo juízo; não declarar anexos que não existem. Não requerer pagamento imediato ou preferência sem base; habilitar não significa receber integralmente nem em data certa. Evitar duplicidade de habilitação e cobrança já satisfeita.
6. ACOMPANHAMENTO: confirmar protocolo no destinatário correto, decisões, plano e quadro, impugnações/pagamentos e comunicações legais. Não recomendar simplesmente aguardar encerramento para ajuizar JEC por valor inferior40SM: competência, situação da massa, sujeição ao plano, efeitos de encerramento e prazos exigem análise própria. Direitos contra coobrigados doart.49§1º não autorizam responsabilizar terceiro pelo mero inadimplemento; observar art.6º-C e fundamento concreto. Não inventar sucessão ou desconsideração. Fontes oficiais e decisões pertinentes devem ser conferidas no tempo. Não protocolar, aceitar deságio ou plano, dar quitação ou votar sem poderes e autorização específica.

## Dicas

• Primeiro identifique fase, edital e destinatário: habilitação/divergência administrativa não é impugnação judicial.
• Confira fato gerador e sujeição(Tema1051); sentença posterior não torna automaticamente extraconcursal crédito anterior.
• Prazos LRF são contados em dias corridos no regime aplicável; retardatária não dispensa examinar decadência falimentar e transição legislativa.
• Classe doart.41 na recuperação não é a ordem falimentar83; quirografário residual é83VIa, nãoVIb.
• Cálculo deve observar corte doart.9ºII e deduções; não índice/juros universais. Não prometa pagamento nem use oJEC como atalho ao concurso.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100041 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
