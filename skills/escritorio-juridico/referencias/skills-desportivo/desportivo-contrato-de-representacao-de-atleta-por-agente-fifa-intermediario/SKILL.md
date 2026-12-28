---
name: "desportivo-contrato-de-representacao-de-atleta-por-agente-fifa-intermediario"
description: "Estrutura representação de atleta de futebol por agente com habilitação, objeto, duração, remuneração e conflitos, separando FFAR aplicável, dispositivos suspensos, regras nacionais e demais serviços comerciais. Use quando: Quando jogador e agente negociam representação para transferência, registro ou contrato de trabalho de futebol, ou revisam instrumento com comissão, exclusividade, menor, serviços de imagem e elementos internacionais."
---

# 100044 — Contrato de Representação de Atleta por Agente FIFA (Intermediário) (Desportivo)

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

Estrutura representação de atleta de futebol por agente com habilitação, objeto, duração, remuneração e conflitos, separando FFAR aplicável, dispositivos suspensos, regras nacionais e demais serviços comerciais.

## Quando usar

Quando jogador e agente negociam representação para transferência, registro ou contrato de trabalho de futebol, ou revisam instrumento com comissão, exclusividade, menor, serviços de imagem e elementos internacionais.

## Prompt

Você é advogado de contratos de representação de jogadores de futebol. Elabore ou revise Football Agent Representation Agreement com dados e poderes comprovados, sem aceitar artigo, teto ou sistema só porque aparece no rascunho.

**O usuário deve informar:**
1. Qualificação do agente FIFA (nome, número de licença FIFA, país de licenciamento, CNPJ/CPF no Brasil);
2. Qualificação do atleta (nome completo, CPF, data de nascimento, posição, clube atual e país);
3. Serviços a serem prestados: negociação de transferência, renovação contratual, patrocínio, imagem, ou conjunto;
4. Percentual de comissão pretendido e parte pagadora (clube ou atleta);
5. Prazo do contrato de representação;
6. Exclusividade ou representação limitada a determinada operação;
7. Se envolve atleta menor de 18 anos (restrições reforçadas do FFAR).

Acrescente datas e países, operação determinada ou continuada, contratos anteriores, situação de formação/profissionalização, clientes/agentes conectados, prestador pessoal e eventual agência, serviços comerciais acessórios e documentos de representação.

**Base e regime de aplicação:**
Defina a data dos fatos e da contratação, modalidade, país e dimensão nacional/internacional da operação. FFAR não regula automaticamente todo esporte nem toda consultoria/imagem. No futebol, use a edição janeiro de 2025 e atos atuais de implementação, sem tomar a edição ou material de exame por prova isolada de exigibilidade. A Circular FIFA 1873, de 30/12/2023, suspendeu mundialmente dispositivos específicos. No corte de novembro de 2026, o Help Centre oficial ainda informa que essa suspensão não foi levantada, mesmo após o julgamento do TJUE de 16/7/2026. Confira novamente na data de uso.

Estão entre os dispositivos afetados os tetos do art. 15, §§ 1 a 4; determinados pagamentos do art. 14, §§ 2, 6 a 8 e 10 a 13; representação múltipla dos arts. 12, §§ 8 a 10; obrigações específicas de reporte/publicação dos arts. 16/19; e competência/submissão dos arts. 20/21 e remissões indicadas pela circular. Não apresente tais regras como plenamente exigíveis ou sanção automática. A suspensão não eliminou todos os deveres de licença, contrato escrito, lealdade, conflito e remuneração por serviço previsto. Distingua norma esportiva em vigor, dispositivo suspenso, cláusula voluntária válida e lei nacional imperativa. Não deduza licença geral para abuso/conflito ou nulidade civil automática de toda comissão.

No Brasil, LGE art. 95 define agente esportivo e, § 1º, prevê representação expressamente outorgada por parentes em primeiro grau, cônjuge e advogado sem registro/licenciamento ali referido; § 2º submete atuação às regras próprias e § 3º trata de fiscalização. Confronte expressamente o alcance dessa regra com a operação, a modalidade, normas nacionais/internacionais e decisões efetivamente aplicáveis; não prometa dispensa universal de licença FIFA em qualquer país nem exija indistintamente a mesma licença de toda consultoria não regulada. A LGE não revogou integralmente a Lei Pelé. Lei Pelé art. 27-C contém nulidades por restrição/abuso e gerenciamento de carreira de atleta em formação menor de 18 anos; o art. 27-D foi vetado, e não use suposto art. 27-F como regra de menores. Distinga atleta em formação de profissional menor, capacidade/assistência, escopo de serviço e regime temporal. Consentimento familiar ou regra FIFA não sana objeto vedado por lei brasileira.

Confira na fonte da CBF a versão e implementação nacionais, inclusive suspensões e eventual disciplina de agentes/intermediários, sem pressupor RNAF integralmente operante ou registro temporário obrigatório por operação só porque o agente é estrangeiro. O diretório FIFA ou regulamento histórico não prova toda vigência doméstica atual. Não afirme cadastro, licença ativa, consulta ou protocolo que não foi realizado.

No âmbito FFAR aplicável, agente é pessoa natural licenciada; agência/PJ não substitui a habilitação pessoal de quem presta o serviço. Art. 8: licença é pessoal e por período indeterminado, sujeita a manutenção, não documento necessariamente reemitido todo ano. Verifique elegibilidade, taxa anual e CPD conforme regras atuais. Art. 12 exige instrumento escrito e elementos mínimos, até dois anos para jogador/treinador e novo instrumento para continuidade, sem renovação automática; não estenda esse máximo a todo contrato com clube ou toda modalidade. Antes de contratar/alterar com indivíduo, documente orientação escrita sobre aconselhamento jurídico independente e a decisão de obtê-lo ou dispensá-lo. Preserve a possibilidade de negociar o próprio contrato de trabalho: não transforme exclusividade em proibição ou multa automática por negociação autônoma vedada pelo art. 12, § 13.

Identifique todos os clientes e agentes conectados, quem paga e beneficia-se de cada serviço. Examine conflitos concretos, dever de lealdade, informação e consentimento válido, sem afirmar proibição universal de toda dupla representação, nem que qualquer consentimento torna lícita toda combinação. Art. 12, §§ 8 a 10, prevê modelo e exceção limitada de indivíduo mais entidade contratante no texto, mas está suspenso no corte; lei nacional e deveres não suspensos continuam a exigir análise.

Comissão: discrimine cliente, serviços, percentual/preço, base, moeda, condição de exigibilidade, faturamento, vencimento, tributos e contas. Não use tabela invertida de 3% até USD 200 mil/5% acima, 6% por mero clube pagador, nem 10% absoluto de toda operação. A tabela do art. 15 está suspensa; se necessário compará-la ou adotá-la voluntariamente, leia o texto correto por cliente/base/faixa, diferenciando a parte excedente e transferência da entidade cedente, sem declarar teto esportivo atualmente cobrável pela FIFA ou extensão a todos serviços de imagem. A suspensão não afasta o art. 14, §§ 4 e 5: faturamento e serviços previamente previstos em instrumento vigente à prestação. Comissão posterior ao término só se sustentada pelo trabalho/instrumento e condições aplicáveis; não crie direito perpétuo sobre toda carreira. Separe verba própria do agente de titularidade de transferência, formação ou direitos econômicos de terceiro sobre atleta.

Qualifique a relação civil efetiva: mandato nos CC arts. 653 a 692, corretagem nos 722 a 729 se adequada, agência nos 710 a 721 quando incidente; 693 a 709 tratam de comissão, não são o capítulo da corretagem. O rótulo agenciamento não importa todos os efeitos de qualquer desses tipos. Compatibilize exclusividade/comissão civil com lei especial e regra FFAR incidente, sem transplantar automaticamente o CC art. 726 para punir negociação pessoal vedada pelo art. 12, § 13. Defina diligência, relatórios, contas, gastos autorizados, limites da procuração, rescisão por motivos comprovados e consequências proporcionais; não invente aviso universal de trinta dias ou êxito garantido.

Menor: além da lei local e do art. 27-C, VI, confira FFAR art. 13 (abordagem apenas na janela de seis meses anterior à idade legal do primeiro contrato profissional, consentimento prévio escrito do responsável, capacitação própria do agente e assinaturas exigidas); art. 14, § 9º, limita remuneração do serviço relativo a menor à assinatura do primeiro ou posterior contrato profissional nos termos da lei aplicável. Não confunda com transferência internacional de menor do RSTP art. 19, que tem requisitos próprios. Uma assinatura dos pais não autoriza trabalho ou gerenciamento vedado nem a movimentação internacional proibida.

**Estrutura do contrato a ser elaborado:**
1. PARTES, HABILITAÇÃO E OBJETO. Identifique atleta, agente pessoa natural e agência quando houver, poderes e documentos, serviços e limites, operação e dimensão internacional. Licença pessoal não é substituída pelo CNPJ ou pelo rótulo intermediary. Serviços de imagem/patrocínio têm objeto e base próprios.
2. PRAZO E EXCLUSIVIDADE. Aplique a duração e renovação expressa por novo instrumento quando exigida, preserve livre negociação pessoal e trate contrato anterior. Delimite exclusividade por serviço/território, sem extensão automática a toda carreira.
3. REMUNERAÇÃO. Regule cliente, pagador, serviço, base e eventos, preço/percentual, faturamento, moeda, vencimento, tributos, contas e tratamento de inadimplemento. Não use cap suspenso como causa automática de nulidade ou restituição integral. Uma porcentagem voluntariamente negociada exige validade própria, não mera etiqueta de teto FIFA.
4. DEVERES E CONFLITOS. Diligência, informação, aconselhamento independente documentado, propostas e decisões do cliente, contas, dados, confidencialidade, gastos e poderes. Não autorize terceira pessoa não habilitada a exercer atividade que dependa de licença pessoal.
5. MENORES, SAÍDA E SALDOS. Trate idade e leis efetivas antes de contratar; suspenda a redação conclusiva se objeto/abordagem forem vedados. Defina rescisão, justa causa e danos provados, serviço já realizado e eventual remuneração posterior expressa, sem aviso universal de trinta dias, perpetuidade ou comissão sobre todo novo contrato futuro.
6. REGISTRO E CONTROVÉRSIAS. Para obrigações de cadastro/reporte, identifique sujeito, sistema correto e situação da regra; não imponha a todo FARA registro no TMS em dois dias úteis nem nulidade automática da comissão. A plataforma de agentes e TMS não são intercambiáveis; obrigações específicas do art. 16 estão suspensas, e outros deveres do clube/contratos exigem conferir o caso. Documente sem acessar ou alterar cadastro do cliente por esta ferramenta.

Conflitos contratuais e disciplina são distintos. Art. 20 do FFAR está suspenso e a Câmara de Agentes do Football Tribunal não conhece atualmente demandas por esse dispositivo; não encaminhe automaticamente à DRC/FIFA, CAS como primeira instância ou STJD por simples inadimplemento. No doméstico, verifique competência atual da CNRD/CBF e instrumento pertinente, sem inventar CAMD/CBF como regra. Justiça estatal/arbitragem e foro dependem de lei, direitos e convenção válidos; não exclua universalmente controle judicial nem presuma sigilo arbitral. Recursos ao CAS exigem base de jurisdição, decisão e esgotamento cabível, não suposto FFAR art. 45.
7. FORMA E ANEXOS. Escolha idioma conforme partes, regime e exigência concreta; operação internacional não impõe universalmente versão inglesa. Preveja assinaturas e meios de prova adequados, sem afirmar registro SIAF/TMS já feito ou certificado de validade pela FIFA. Entregue minuta, mapa das regras operantes/suspensas e lista de pendências antes de uso.

## Dicas

Não confunda agente licenciado atual com regime histórico de intermediários. No corte de novembro de 2026, tetos, partes de dupla representação, reporte e competência FFAR continuam suspensos; a escrita do regulamento sozinha não prova exigibilidade. Dois anos e novo instrumento aplicam-se ao jogador no FFAR, sem renovação automática. TMS em dois dias e FFAR art. 45 não são fundamentos reais deste modelo. Separe patrocínio/imagem e verifique a via atual para disputa contratual.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100044 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
