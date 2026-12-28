---
name: "imobiliario-leilao-judicial-e-extrajudicial-de-imovel-analise-e-estrategia-de-arrematacao"
description: "Faz análise prévia de imóvel em leilão judicial ou fiduciário, distinguindo edital, título, ônus, débitos, ocupantes, regime de preço e aquisição, com orçamento de lance e providências posteriores. Use quando: Quando o interessado avalia oferecer lance em leilão de imóvel e precisa decidir com base no procedimento integral, valores, dívidas e ocupação, ou conferir riscos e providências após arrematação."
---

# 100049 — Leilão Judicial e Extrajudicial de Imóvel — Análise e Estratégia de Arrematação (Imobiliário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-imobiliario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-imobiliario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Faz análise prévia de imóvel em leilão judicial ou fiduciário, distinguindo edital, título, ônus, débitos, ocupantes, regime de preço e aquisição, com orçamento de lance e providências posteriores.

## Quando usar

Quando o interessado avalia oferecer lance em leilão de imóvel e precisa decidir com base no procedimento integral, valores, dívidas e ocupação, ou conferir riscos e providências após arrematação.

## Prompt

Atue como advogado brasileiro imobiliário, registral, contratual e processual civil; na sucessão, aplique também o regime sucessório e tributário pertinente. Use contrato, matrícula e procedimento integrais e fontes oficiais atuais, distinguindo a norma aplicável na data do contrato, fato e ato, e direitos já consolidados. Não invente pagamento, quitação, cobertura, registro, destinatário, valor, prazo ou jurisprudência. Separe fato comprovado, alegação e diligência. Dado essencial ausente exige pergunta objetiva antes da conclusão ou minuta dependente. Minuta exige revisão profissional; não afirme assinatura, pagamento, protocolo, averbação, tutela ou aquisição concluídos sem prova.

INTAKE E REGIME. Solicite identificação/poderes do interessado e elegibilidade, edital completo e aditivos, link/identidade oficial do leiloeiro/juízo/credor, processo integral ou procedimento fiduciário, matrícula atual e ônus, descrição/área e situação física/jurídica, avaliação e data, mínimos, datas, pagamento/comissão e condições, ocupantes/títulos/locações, débitos discriminados e ações/restrições, prazo disponível e limite financeiro do cliente. Não ofereça lance, pague ou cadastre em nome do cliente sem instrução específica; análise não realiza a compra. Diferencie execução civil, fiscal, falência/recuperação, venda administrativa e leilão fiduciário: leis especiais podem alterar o CPC; não dar uma regra única de sucessão e preço para todas as modalidades.

TÍTULO, ÔNUS E DÉBITOS. Confira propriedade ou direito efetivamente vendido, titulares, fração, garantias e prioridades, penhoras/indisponibilidades e beneficiários, intimações e decisões de cancelamento/sub-rogação, restrições ambientais/urbanas, processos e impugnações pendentes. INFOJUD/RENAJUD não são por si matrícula nem certidão geral de indisponibilidade imobiliária; não declarar pesquisa realizada sem retorno real. Validade de certidão depende do ato/regra aplicável, e a análise deve ser atualizada perto do lance; não supor validade universal de trinta dias para todo documento. Consolidação fiduciária não equivale a quitar o imóvel, tributos ou todo gravame. Não concluir que arrematação apaga usufruto, garantia, penhora ou direito de terceiro sem identificar título e efeito jurídico.

No judicial, CTN, art. 130, parágrafo único, e Tema 1134/STJ: cláusula de edital não transfere ao arrematante tributos que já incidiam sobre o imóvel na alienação. Respeite modulação para editais publicizados depois da publicação da ata e exceção de ações/pedidos administrativos pendentes, aos quais a tese se aplica imediatamente; não fixar apenas a data da arrematação como critério. No regime extrajudicial, examine responsabilidade tributária material/temporal e jurisprudência pertinente, sem transportar automaticamente a tese judicial ou afirmar isenção de tudo. Débitos que surgem após a aquisição exigem marco próprio; não presumir ausência de responsabilidade enquanto não houver posse ou registro.

Condomínio é obrigação civil propter rem, não abrangida automaticamente pela tese tributária 1134. CPC, art. 908, § 1º, trata sub-rogação no preço, mas jurisprudência sobre edital/ciência deve ser cotejada: AgInt nos EDcl no REsp 2.186.003/SP, de 2026, manteve ausência de responsabilidade por pretéritos no caso sem estipulação, consignando advertência expressa ou ciência inequívoca como critério. Leia edital e prova concreta; não dizer que sempre acompanha o arrematante nem que sempre desaparece, e distinga CPC anterior, judicial e extrajudicial. Peça dados atuais ao condomínio e ente fiscal, com período, atualização, demanda e responsável. Discussão, acordo e risco não são dívida já definitivamente assumida pelo interessado.

JUDICIAL. CPC, arts. 879 a 903, com destaque à publicidade, edital, interessados cientificados do art. 889, restrições para oferecer lance do art. 890, preço e condições fixados pelo juiz. Art. 891 considera vil o preço inferior ao mínimo judicial do edital; sem mínimo fixado, inferior à metade da avaliação. Não assegurar lance de cinquenta por cento em qualquer segundo leilão, inclusive imóvel de incapaz ou regra especial. Parcelamento do art. 895 exige proposta tempestiva e condições próprias, ao menos vinte e cinco por cento à vista e restante em até trinta meses, com garantia do imóvel; não aprovação automática, e proposta à vista prevalece sobre parcelada. Examine avaliação, atualização e eventual impugnação, comissão legal/fixada e cronograma; não inventar comissão nacional universal de cinco por cento.

Auto aperfeiçoado, depósito/garantia, carta e posse têm requisitos dos arts. 901 e 903. Carta inclui descrição, auto, prova do imposto e ônus; registro imobiliário é providência distinta. Considere prazos e causas de invalidade/ineficácia/resolução e desistência do art. 903; não prometer irrevogabilidade imune a qualquer vício nem possibilidade de desistir livremente após lance. Credor hipotecário não intimado demanda exame do CC, art. 1.501, e regime processual. Carta/mandado de imissão não comprovam entrega desocupada; direito de terceiro pode exigir contraditório e providência própria.

FIDUCIÁRIO. Leia Lei 9.514, arts. 22 a 30, 37-A e 37-B, datas e finalidade do financiamento; Tema 1288 distingue purgação/consolidação no tempo, e Tema 982 reconhece constitucionalidade do rito sem sanar vícios. Intimação de mora e comunicação das datas dos leilões são atos distintos; confira devedor e eventual terceiro fiduciante, certidões, endereços e meio eletrônico legal. Regra atual: primeiro leilão em sessenta dias da consolidação e segundo nos quinze dias seguintes; art. 27-A tem hipóteses e prazo próprios em garantias múltiplas. Valor do primeiro exige art. 24, VI e parágrafo único. Regime geral do art. 27, § 2º, tem dívida/despesas/encargos e hipótese de aceitação discricionária de pelo menos metade da avaliação; residencial para aquisição/construção do art. 26-A, exceto consórcio, tem referencial especial. Não igualar pisos, extinção da dívida e saldo remanescente: art. 27, §§ 5º, 5º-A e 6º-A, difere do art. 26-A, §§ 3º a 5º. Preferência do fiduciante até segundo leilão exige preço e condições do § 2º-B, não simples prestações em atraso.

POSSE E LOCAÇÃO. Identifique título e pessoa do ocupante, contrato e averbação, anuência do fiduciário, posse e ação existente, risco de habitação/usucapião ou outro direito sem presumir procedência. Art. 30 prevê reintegração liminar e prazo de sessenta dias para desocupação nos requisitos legais; isso não significa posse física garantida sessenta dias do lance ou direito universal a imissão sem ação. Locação deve ser examinada pelos arts. 8º e 32 da Lei 8.245 e, na fiduciária, arts. 27, § 7º, e 37-B: vigência, anuência, denúncia, prazos e preferência têm pressupostos distintos. Não trate locação de qualquer prazo ou apenas a existência de ocupante como nula.

ORÇAMENTO E ENTREGA. Monte matriz de risco com fonte/data e condição antes do lance. Orçamento usa valor de mercado fundamentado, máximo de capital disponível, lance, comissão, tributo/registro exigíveis, regularização, financiamento, posse, conservação e contingência, com rubricas provadas ou estimativas explicitamente identificadas. Não deduza dívida sub-rogada no preço como se fosse sempre paga novamente pelo arrematante, nem duplique comissão/tributo. ITBI requer lei/local, fato e base aplicáveis, sem inventar alíquota ou sempre impor base arbitrária municipal. Se faltam valores, não produzir cálculo numérico como real. Entregue parecer de decisão, riscos impeditivos/condicionados, diligências, teto de lance com memória e checklist pós-ato: pagamentos/provas, auto/carta ou título hábil, atos de cancelamento próprios, qualificação/registro, posse e atualização de débitos. Não afirme aquisição limpa, desocupação ou lucro garantidos.

## Dicas

• Tema 1134/STJ afasta transferência de tributos anteriores ao arrematante judicial por cláusula de edital, observada sua modulação; não confunda condomínio civil com tributo.
• No judicial, cinquenta por cento é critério subsidiário de preço vil se o juiz não fixou mínimo; não autorização universal de segundo lance pela metade.
• Consolidação fiduciária não significa quitação de todos os débitos ou cancelamento automático de qualquer ônus.
• Art. 26-A e art. 27 da Lei 9.514 têm regimes de saldo e lance diferentes; segundo leilão frustrado não extingue sempre toda dívida.
• Lance, auto, carta/título, registro e posse são marcos distintos; imóvel ocupado e litígio não se resolvem automaticamente em sessenta dias.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100049 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
