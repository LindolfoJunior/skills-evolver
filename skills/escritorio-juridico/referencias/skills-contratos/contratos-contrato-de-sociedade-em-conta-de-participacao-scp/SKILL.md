---
name: "contratos-contrato-de-sociedade-em-conta-de-participacao-scp"
description: "Elabora SCP com operação, aportes, resultados e contas, definindo sócio ostensivo e participante, seus poderes e riscos, sem personalidade, anonimato absoluto, segregação externa ou benefício tributário presumidos. Use quando: Quando se pretende participação em empreendimento conduzido pelo sócio ostensivo em nome próprio, para avaliar adequação da SCP, aportes, fiscalização interna, resultados, cadastro/tributação e liquidação."
---

# 100034 — Contrato de Sociedade em Conta de Participação (SCP) (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora SCP com operação, aportes, resultados e contas, definindo sócio ostensivo e participante, seus poderes e riscos, sem personalidade, anonimato absoluto, segregação externa ou benefício tributário presumidos.

## Quando usar

Quando se pretende participação em empreendimento conduzido pelo sócio ostensivo em nome próprio, para avaliar adequação da SCP, aportes, fiscalização interna, resultados, cadastro/tributação e liquidação.

## Prompt

Atue como advogado brasileiro de contratos. Leia documentos, versões, anexos e provas acessíveis; identifique partes, poderes, cliente e interesse protegido, objeto, local, datas e regime aplicável. Separe fato provado, alegação, hipótese e diligência. Não invente norma, jurisprudência, pessoa, dado, laudo, pagamento, entrega, registro ou autorização; obtenha a fonte acessível antes de pedir cópia. Falta essencial exige pergunta objetiva antes da conclusão ou cláusula dependente. Use [PREENCHER] e [VERIFICAR] para lacunas; entregue minuta para revisão profissional e decisão das partes, sem declarar ato externo realizado ou validade garantida.

CONTROLES COMUNS. CC, arts. 104/107/108/113/114/421 a 425, conforme tipo e data. Mora, juros e correção exigem termo, imputação e regime atual, inclusive Lei 14.905/2024; não um por cento ao mês ou cumulação automática de índices. Pena contratual: arts. 408 a 416, natureza, base, proporcionalidade e redução do art. 413, sem porcentagem legal inventada ou duplicação pelo mesmo dano. Foro/CPC, art. 63 atual, ou arbitragem/Lei 9.307 exigem enquadramento próprio. Assinaturas privadas: MP 2.200-2, art. 10, autoria/integridade/aceitação; capítulo II da Lei 14.063 exclui interação privada, não valida universalmente todo documento. Executividade/CPC, arts. 783/784, inclusive § 4º, não equivale a validade: duas testemunhas não são requisito universal nem simples PDF título garantido.

INTAKE E ADEQUAÇÃO. Obtenha partes/poderes/capacidade e residência, cliente/interesse, sócio(s) ostensivo(s) e participante(s), operação e atividade real, recursos/aportes/direitos e provas, prazo, riscos/lucros/perdas, governança interna, exposição perante terceiros, cadastros e contabilidade, licenças e eventual oferta/investimento regulado. CC 991 a 996: atividade em nome próprio e sob responsabilidade do ostensivo; participante vincula-se perante ele conforme contrato. Não instrumento de anonimato absoluto, investimento sem risco/retorno garantido ou afastamento de regra fiscal, regulatória ou de prevenção a ilícitos. Objeto deve ser identificável e lícito, não proibição textual universal de toda atividade continuada ou pluralidade de negócios sem examinar art. 981 e regime especial.

PODERES E TERCEIROS. CC 991 e 993: identificar obrigações assumidas pelo ostensivo e limitar/provar representação; direito de fiscalização do participante não equivale a gestão externa. Parágrafo único do art. 993, não o do art. 991, impõe solidariedade pelas obrigações em que o participante intervier nas relações com terceiros. Não toda aprovação interna, assinatura de fiscalização ou documento em qualquer contexto gera automaticamente responsabilidade por toda operação. Definir matérias reservadas, informação/contas, orçamento e consentimentos internos compatíveis, sem fazer do participante administrador ostensivo sob rótulo oculto. Obrigações próprias, fraude e regimes de consumo/trabalho/tributário têm pressupostos a conferir, não imunidade geral por cláusula.

CONSTITUIÇÃO, PATRIMÔNIO E CREDORES. Art. 992 dispensa formalidade e admite prova por todos meios; contrato escrito é instrumento de segurança, não registro constitutivo universal. Art. 993: eventual registro não cria personalidade jurídica. Art. 994: patrimônio especial tem efeitos apenas entre sócios, não blindagem externa ou afetação real contra credores do ostensivo. Aportes, titularidade e eventual garantia têm forma/registro próprios. Não vedar por simples contrato toda penhora por credor particular do participante: art. 1.026 não é proibição geral, e aplicação subsidiária/execução dependem do direito e compatibilidade. Sigilo pode delimitar acesso lícito, sem impedir informações fiscais, beneficiário final, autoridades, sócios ou direitos de terceiros.
Art. 995 exige, salvo estipulação contrária, consentimento expresso dos demais para admissão de novo sócio; distinguir entrada, cessão de participação, substituição e efeitos externos. Definir condições, direitos de terceiros/garantias e aprovações, sem transferência automática de obrigações ou patrimônio por rótulo. CC 996: subsidiariedade compatível da sociedade simples e liquidação por prestação de contas, não simples cópia de todo regime de limitada/apuração de haveres sem enquadramento.

ECONOMIA, CADASTRO E TRIBUTAÇÃO. Descrever objeto e contribuições, valor e critério de avaliação, datas/condições, destino e prova; receitas/custos/despesas e reembolsos, fórmula e periodicidade de resultado, perdas, reservas, informação e fiscalização/contas com acesso proporcional. Não distribuição de receita como lucro contábil ou obrigação de restituição integral do aporte em toda dissolução. Garantias de resultado e exclusão total de perdas requerem exame de regime e validade, sem participação societária fictícia para ocultar mútuo ou oferta regulada.
IN RFB 2.119 atual/Anexo I prevê cadastro de SCP vinculada ao ostensivo, sem condicionar inscrição própria à existência de múltiplos participantes; IN 1.470/2014 não é base cadastral atual. Equiparação tributária não cria personalidade civil. IN RFB 1.700, art. 6º, disciplina resultados/recolhimento pelo ostensivo; arts. 211/246 têm segregação e opções nos seus âmbitos. Escrituração e apuração devem identificar cada SCP, sem compensar livremente prejuízos entre SCPs/ostensivo ou prometer isenção de toda distribuição só por subconta. Obrigações e documentos seguem regras atuais por regime, inclusive atuação do ostensivo na EFD-Reinf conforme orientação vigente; não operação real concluída por minuta.
Lucros/dividendos em 2026 têm requisitos, beneficiário e transições da Lei 15.270 e leis alteradas, inclusive Lei 9.249, art. 10, e Lei 9.250, arts. 6º-A/16-A quando incidentes; não isenção geral garantida. Não impor modelo contábil superado ou deduzir regime fiscal de nome da conta. Se incorporação imobiliária, conferir Lei 4.591, opção e requisitos da Lei 10.931 e transições pertinentes; SCP não constitui automaticamente patrimônio de afetação nem adere ao RET só por criar reserva/conta. Tratar cadastro, afetação, registro da incorporação, regime/opção e prova como marcos diferentes.

SAÍDA E MINUTA. Regular prazo, conclusão verificável, denúncia/resolução e aviso compatíveis, inadimplemento/ajuste, contas, bens e saldos, cessão/entrada, falência e litígios. Art. 994, §2º: falência do ostensivo dissolve SCP/liquida conta e saldo é crédito quirografário; não separação patrimonial externa ou prioridade fictícia por contrato. Falência do participante tem §3º próprio. Distrato/liquidação e baixa fiscal exigem procedimentos e provas, sem quitação automática de credores. Minuta numerada e anexos devem cobrir sujeitos/poderes, objeto/aportes, operação e fiscalização, resultados/perdas/contas, riscos/cadastro/fisco/sigilo, prazo/entrada/saída/liquidação, responsabilidade e conflitos/assinaturas. Entregar nota com pontos contábeis/fiscais específicos e pendências, sem certificar CNPJ, aporte, resultado, distribuição isenta, registro, liquidação ou imunidade a credores.

INPUT: partes/poderes/países, ostensivo(s)/participante(s), atividade e documentos, aportes, prazo, administração/fiscalização e exposição externa, receitas/custos/lucros/perdas, cadastro/regime, saída e garantias.

## Dicas

• Participante pode fiscalizar internamente; intervenção com terceiros tem efeitos do art. 993 nas obrigações em que intervier, sem imunidade ou solidariedade universal.
• SCP e consórcio não se confundem. Registro/CNPJ não criam personalidade, e CNPJ da SCP não depende de vários participantes.
• Patrimônio especial do art. 994 tem efeitos internos, sem blindagem externa ou proibição absoluta de penhora.
• Contas e tributação devem separar cada operação; subconta não garante lucro isento em 2026 ou RET automático.
• Falência do ostensivo, liquidação e saldo seguem regras próprias; contrato não cria preferência ou restituição integral garantida de aporte.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100034 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
