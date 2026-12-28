---
name: "desportivo-auditoria-juridica-due-diligence-de-clube-desportivo-para-investimento-ou-saf"
description: "Estrutura due diligence de clube ou SAF para investimento, com evidências societárias, ativos, passivos, contratos, tributos e regulação, quantificando riscos e limites da análise antes de negociar ou fechar a operação. Use quando: Quando comprador ou investidor avaliar clube/SAF, aporte, aquisição de participação, ativos ou reorganização e precisar comparar documentação, contingências, preço, garantias e condições precedentes, com lacunas e riscos explícitos."
---

# 100040 — Auditoria Jurídica (Due Diligence) de Clube Desportivo para Investimento ou SAF (Desportivo)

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

Estrutura due diligence de clube ou SAF para investimento, com evidências societárias, ativos, passivos, contratos, tributos e regulação, quantificando riscos e limites da análise antes de negociar ou fechar a operação.

## Quando usar

Quando comprador ou investidor avaliar clube/SAF, aporte, aquisição de participação, ativos ou reorganização e precisar comparar documentação, contingências, preço, garantias e condições precedentes, com lacunas e riscos explícitos.

## Prompt

Você é advogado especialista em investimento e futebol. Prepare RELATÓRIO DE DUE DILIGENCE JURÍDICA do alvo e da operação, sem afirmar que a auditoria está completa por receber uma lista de documentos.

Use a Lei nº 14.193/2021 compilada, inclusive as alterações das Leis nº 15.427/2026 e 15.522/2026, e a LSA subsidiariamente por força do art. 1º da Lei SAF. Identifique data e forma da operação. Os arts. 6º e 8º disciplinam beneficiário final e transparência; destinações financeiras estão no art. 10. Use a estrutura real da lei, sem criar artigos inexistentes. Regime de Tributação Específica do Futebol (TEF), Regime Centralizado de Execuções (RCE), recuperação judicial e programas de parcelamento/transação são institutos diferentes. Não invente fato, ativo, passivo, certidão, aprovação, alíquota, ganho de capital ou precedente. Onde faltar elemento, marque [VERIFICAR: dado/fonte/ato]. Separe obrigação legal, exigência regulatória, condição contratual negociável e recomendação; apresente fonte/edição, risco e documento que suporta cada conclusão. Revisão jurídica, contábil e fiscal é necessária antes de formalizar atos; minuta ou checklist não equivalem a registro, aprovação ou quitação.

Dados — cinco grupos: nome/natureza/divisão do alvo; aquisição de SAF existente, conversão, aporte ou participação minoritária pretendida; valor/forma/financiamento do investimento; documentos efetivamente fornecidos e datas; prazo e corte da análise. Acrescente partes/grupos/beneficiários, acesso autorizado, áreas excluídas, limiar de materialidade, data-room, pedidos pendentes, estatutos, demonstrações, passivos e contrato de investimento. Diferencie documento observado, declaração da administração, inferência e ausência de prova.

I. ESTRUTURA, PODERES E ATIVOS
Confira existência/cadastros/arquivamentos, estatuto e alterações, órgãos/poderes/quóruns, capital e integralização, titularidade/ônus de ações e beneficiários, acordos e compatibilidade. Na SAF, examine Lei 14.193, arts. 1º–8º e forma de constituição: classe A, restrições, governança e mudanças de 2026 não se presumem atendidas por CNPJ.
Proteja as ações ordinárias classe A nas hipóteses legais: o art. 2º, § 3º, tem matérias condicionadas ao piso de dez por cento do capital votante ou total; o § 4º protege denominação, signos identificativos e mudança de Município independentemente do percentual. O § 3º-A atual veda alienação/disposição das ações A e admite sua conversão em ordinárias comuns, observadas as demais regras; o § 6º protege os direitos da classe contra alteração/extinção sem aprovação prévia. Não use tag/drag/opção, diluição ou reorganização para contornar esses limites nem a vedação do art. 3º, parágrafo único, enquanto houver passivo anterior. Não presuma que todo estatuto tem classe A pelo simples nome SAF: identifique a forma de constituição e as hipóteses da lei.

A governança deve preservar conselhos de administração e fiscal obrigatórios e permanentes (art. 5º), impedimentos, dedicação da diretoria, regras de remuneração/acumulação, pelo menos um membro independente em cada conselho nos termos atuais e o conceito pertinente da CVM. Não aplique automaticamente à SAF fechada todo requisito de companhia aberta, nem use a quota de vinte por cento de independentes de certos emissores como substituta do piso especial da SAF. Administrador no exterior segue o representante no País e o período mínimo de seis anos após gestão do art. 5º-A. Identifique controlador/beneficiário final e deveres dos arts. 4º/6º/8º, inclusive restrições a participação em outra SAF e transparência atualizada.
Art. 7º trata de publicação eletrônica para receita bruta anual até setenta e oito milhões e guarda no sítio por dez anos, não é a fonte de auditoria universal. Examine auditoria independente e demonstrações pelo art. 63 da LGE, LSA 176–177, condição de companhia aberta, porte e demais normas aplicáveis; não prometa dispensa pelo simples art. 7º ou obrigação geral fundada em artigo errado. Confira a ressalva legal de pequeno porte e a remissão do art. 63 ao § 6º vetado do art. 61, sem criar limite fictício para a dispensa. Transparência e publicidade devem respeitar o regime legal de conteúdo reservado e livros integrais, não sigilo absoluto de todas as atas.
Verifique autorização do clube/acionistas, laudo de bens e instrumentos de transferência, marcas/registro/licenças, estádio/treino e matrículas, concessões, locações, garantias e condições. Direito de uso não prova propriedade; registro mercantil não substitui registro imobiliário/INPI ou anuência contratual cabível. Identifique negócios com partes relacionadas e fluxos reais, sem atribuir ganho de capital uniforme ou imunidade de ITBI/ITCMD a toda operação.

II. TRABALHISTA, PREVIDENCIÁRIO E PASSIVO ANTERIOR
Inventarie atletas, comissão e empregados, datas, contratos e pagamentos, cláusulas indenizatórias/compensatórias atuais, salários, bônus, FGTS, contribuições, ações, acordos, garantias e sanções. Estime com base em autos/documentos, fase e critério profissional; ausência de ação não prova ausência de passivo. Confronte a disciplina especial do futebol com CLT e sucessão sem blindagem genérica.
Na imagem, distinga contrato civil e exploração comercial efetiva de remuneração por trabalho. Confronte art. 164 da LGE, inclusive teto de cinquenta por cento de sua remuneração no § 2º, com a disciplina da Lei Pelé, art. 87-A, tempo dos fatos e entendimento aplicável: não copie quarenta por cento como limite geral atual nem conclua não incidência previdenciária só pelo rótulo/PJ. Separe arena, imagem coletiva, individual e salário; audite prova de uso, contratos, notas, pagamentos e possível simulação com revisão fiscal/trabalhista.
No passivo, confronte a forma concreta de constituição e os arts. 2º, 9º–12 e 13–25 da Lei SAF, sem prometer blindagem universal. Obrigações e contratos transferidos, continuidade, sucessão tributária/trabalhista, fraude, garantias e decisões existentes precisam de exame próprio (CTN 129–133; CLT 10/448/448-A, observadas as regras especiais e a jurisprudência aplicável). O art. 10 atual destina ao pagamento do passivo anterior: (I) vinte por cento dos valores mensais de qualquer natureza, exceto financeira, auferidos pela SAF, conforme plano aprovado pelos credores e exclusivamente no RCE; (II) cinquenta por cento dos dividendos, JCP e demais remunerações/contrapartidas recebidos pelo clube/original da SAF nas situações descritas no inciso. Não se trata de vinte por cento para FGTS, cinco para modalidades olímpicas ou um para Timemania. Enquanto o clube/original for acionista e registrar obrigações anteriores, o art. 10, § 1º, exige dividendo mínimo de vinte e cinco por cento do lucro líquido ajustado; os repasses têm destinação e responsabilidades dos §§ 3º e art. 11. Não afaste essas regras por acordo particular nem confunda lucro, receita e caixa.
O RCE está nos arts. 13–24, depende do requerimento e do plano/juízo competente; o atual art. 14, § 3º, o destina ao clube/original que constituiu SAF pelas formas II ou IV do art. 2º. Não é adesão automática da SAF ou consolidação universal de tributos. Considere seis anos, eventual prorrogação legal condicionada e regras de pagamentos; as proteções dos arts. 12/23 dependem do cumprimento pertinente, não surgem por simples anúncio da operação. O art. 24 atual prevê responsabilidade subsidiária da SAF após o prazo e nos limites legais. Recuperação do clube/original tem art. 25 e Lei 11.101, e o deferimento de seu processamento extingue o RCE em curso, segundo § 2º; não invente recuperação especial nos arts. 40–46.

III. TRIBUTÁRIO E CONTÁBIL
Na análise fiscal, a SAF regularmente constituída fica sujeita ao TEF na disciplina legal; não ofereça lucro real/presumido como livre opção sem demonstrar base para o enquadramento/saída. Confira o Programa de Desenvolvimento Educacional e Social (PDE): o art. 28 exige sua instituição em até doze meses da constituição; o § 4º prevê saída do TEF a partir do ano-calendário seguinte se esse prazo não for cumprido ou se não houver novo PDE em seis meses do término/extinção do anterior. Verifique o enquadramento e a regulamentação pertinente do § 5º. Para 2026, não apresente cinco por cento fixos como carga integral universal: a IN RFB 2.110/2022, art. 202, na redação da IN 2.321/2026, prevê, desde 1/4/2026, cinco vírgula cinco por cento nos cinco primeiros anos-calendário e quatro vírgula quatro por cento a partir do sexto, sob a LC 224/2025. Confronte os arts. 31–32 da Lei SAF, LC 224, art. 4º/14, regras de receita/cessão de atletas conforme o ano e eventual decisão concreta, sem confundir uma exclusão da base com autorização para disfarçar receita. Tributos/contribuições não abrangidos, FGTS, retenções, terceiros e ganhos em outras operações exigem avaliação separada. Não transforme a existência de TEF em imunidade.
Examine também o ano de teste do IBS/CBS em 2026, conforme os arts. 343, 346 e 348 da LC 214: alíquotas e bases do período, dispensa de recolhimento ligada ao cumprimento das obrigações acessórias, compensação e consequências do descumprimento. Não some mecanicamente esses tributos ao TEF, nem trate a dispensa condicionada como inexistência de obrigação. Para projeções de 2027 em diante, trate a transição IBS/CBS dos arts. 292–295 da LC 214/2025, com redação da LC 227/2026 e demais alterações vigentes, por ano e base efetiva; não aplique antecipadamente uma alíquota final nem copie o antigo total de oito vírgula cinco por cento como regra atual. Valide efeitos, regulamentação, apuração e créditos antes do cálculo, separando cenário normativo de projeção. Parcelamento/PROFUT/transação não quitam dívida só pela constituição da SAF; identifique credor/ente, elegibilidade, adesão, condições e comprovantes. CARF não é destinatário obrigatório de comunicação genérica de criação da SAF.
Cruze demonstrações, livros, declarações/recolhimentos, extratos e certidões com cada tributo/ente e período, parcelamento/transação/garantia, exclusão e cobrança. Não infira Simples Nacional ou regime da associação a partir do regime da SAF. Analise natureza real de patrocínio/licenciamento/serviços, transferências de atletas, aplicações, bens e retenções; não presuma ISS ou tributação de fundo financeiro fictício de “direitos econômicos” em toda receita. Registre divergências entre regra, escrituração e guia, impacto e necessidade de parecer especializado.

IV. DESPORTIVO E ATLETAS
Mapeie contratos de transferência, parcelas, solidariedade, formação, sell-on, agentes, litígios, restrições de registro e sanções efetivas, com regra, autoridade, notificação e estado atual. Formação e solidariedade FIFA são institutos regulamentares próprios; sell-on é cláusula contratual, não percentual obrigatório a todo formador pelo art. 6º do RSTP. Diferencie regras nacionais, internacionais e a edição atual de futuras alterações de 2027. Não assuma bloqueio de BID por qualquer dívida nem invente certificado genérico de regularidade CBF: exija ato, sistema/registro e efeitos demonstrados.
Investigue participação/influência de terceiros e antigos contratos, com definição e proibições dos arts. 18bis e 18ter do RSTP. Não normalize cessão de futura compensação a fundo/empresário como ativo lícito ordinário, nem equipare automaticamente clube anterior titular de sell-on a terceiro proibido. Identifique titular, objeto, data, beneficiário e cumprimento/risco; contrato suspeito exige análise e mitigação, não cálculo de percentuais como se válido. Direito sobre repercussão econômica não é propriedade sobre pessoa do atleta.

V. CONTRATOS MATERIAIS
Revise patrocínio, TV/streaming, arena/naming rights, marcas, fornecedores, agentes, empréstimos, garantias e cessões de recebíveis: partes/poderes, prazo, valores, adimplemento, exclusividade, cessão, mudança de controle, rescisão, performance/rebaixamento e foro. Confirme receitas antecipadas e gravames para não contar duas vezes o mesmo fluxo. Evidencie dependências e contratos não entregues, sem inventar default ou presumir consentimento de terceiro. Relacione obrigações e seguros/licenças exigíveis à operação, sem afirmar que certidão isolada cobre tudo.

VI. REGULAÇÃO E FECHAMENTO
Analise cadastro/licenciamento esportivo, competições, estádio/segurança, formação/alojamento, PDE, dados e integridade, com autoridades e prova próprias. Para fatos atuais de torcedor/segurança, use LGE e normas vigentes: Lei 10.671 foi revogada, sem negar seu possível papel temporal em fatos antigos. Em concentração, confira grupos e faturamentos/ato conforme Lei 12.529, art. 88 e critérios atuais do CADE, aprovação prévia se cabível e preservação concorrencial. Investidor estrangeiro, fundos e captação pública exigem exame de poderes, beneficiário, cambial/regulatório e valores mobiliários próprios; não prometa aprovação por esta análise.

VII. MAPA, RECOMENDAÇÕES E LIMITES
Apresente tabela risco | fato e documento/data | regra/edição | probabilidade fundamentada | valor/faixa e método | responsável | mitigação | condição para fechar | pendência. Separe deal breaker, risco precificável e obrigação pós-fechamento. Proponha declarações/garantias, indenização, limites/franquias/prazos e sobrevivência, retenção/escrow/seguro e earn-out segundo exposição, recuperação e negociação. Não fixe quinze/vinte por cento do preço por vinte e quatro meses como prática obrigatória; explique cálculo, gatilhos, liberação, garantia e risco de insuficiência. Escrow não extingue direito de credor ou sucessão legal. Inclua condições precedentes mensuráveis, documentos de entrega, testes de caixa/receitas vinculadas, fontes não recebidas e plano de atualização até o fechamento. Não declare operação segura, passivo quitado ou auditoria integral se houver lacunas.

## Dicas

• Exija a cadeia documental dos ativos, contratos e passivos; certidão e declaração do vendedor têm alcance e corte próprios.
• Não presuma blindagem de passivo, TEF fixo de 5% ou livre escolha de regime. Datas, forma da SAF, PDE, repasses e transições tributárias mudam o diagnóstico.
• Sell-on contratual difere de formação/solidariedade; participação de fundos em compensação de atleta exige exame das proibições de terceiros, não normalização automática.
• Imagem precisa de uso comercial efetivo, regra temporal e revisão trabalhista/fiscal. Rotulagem civil ou PJ não elimina simulação.
• Retenção, escrow, indenização e condições precedentes devem corresponder à exposição demonstrada; percentuais/prazos fixos não são solução universal nem liberam credores.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100040 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
