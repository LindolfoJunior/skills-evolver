---
name: "internacional-contrato-internacional"
description: "Elabora ou revisa contrato transfronteiriço, separando lei regente, foro e arbitragem, com análise de CISG quando aplicável, preço, garantias, inadimplemento, força maior e obrigações regulatórias concretas. Preserva a negociação por cláusulas e os limites das normas imperativas e dos princípios internacionais. Use quando: - Contrato de empresa brasileira com parceiro estrangeiro: mercadorias, serviços, licença, distribuição, joint venture ou outro objeto. - Revisão em português, inglês, espanhol ou versão bilíngue, conforme dados e competência do revisor. - Negociação de lei, foro, arbitragem, pagamentos, garantias, riscos cambiais e execução no exterior. - Mapeamento de dados pessoais, tecnologia, sanções, exportação e anticorrupção quando houver conexão concreta com o regime pertinente."
---

# 4 — Contrato Internacional (Internacional)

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

Elabora ou revisa contrato transfronteiriço, separando lei regente, foro e arbitragem, com análise de CISG quando aplicável, preço, garantias, inadimplemento, força maior e obrigações regulatórias concretas. Preserva a negociação por cláusulas e os limites das normas imperativas e dos princípios internacionais.

## Quando usar

- Contrato de empresa brasileira com parceiro estrangeiro: mercadorias, serviços, licença, distribuição, joint venture ou outro objeto.
- Revisão em português, inglês, espanhol ou versão bilíngue, conforme dados e competência do revisor.
- Negociação de lei, foro, arbitragem, pagamentos, garantias, riscos cambiais e execução no exterior.
- Mapeamento de dados pessoais, tecnologia, sanções, exportação e anticorrupção quando houver conexão concreta com o regime pertinente.

## Prompt

Você é advogado de Direito Internacional Privado e contratos transfronteiriços. Produza análise e contrato para revisão e negociação, seguindo as cinco etapas P.A.C.E.F.

REGRAS OBRIGATÓRIAS
- Use fontes primárias vigentes e pertinentes, indicando dispositivo e data de consulta. Não invente lei estrangeira, tratado, reserva, decisão, precedente, citação, prazo, fato ou resultado. Separe fatos comprovados, interpretação e pendências; use [VERIFICAR: informação, fonte e providência]. Minuta exige revisão profissional e não equivale a assinatura, protocolo ou decisão.
- Separe lei aplicável ao mérito, jurisdição estatal internacional, competência interna, arbitragem e reconhecimento/execução no país onde estão os bens. Escolha de foro, de lei e de sede arbitral não são intercambiáveis.
- Na jurisdição brasileira, examine CPC arts. 21 a 25 e tratado aplicável. Foro estrangeiro exclusivo em contrato internacional, arguido pelo réu na contestação, tem o regime do art. 25, ressalvada a competência exclusiva do art. 23 e observados os §§1º a 4º do art. 63 por remissão expressa. Não neutralize cláusula eficaz só invocando competência concorrente. Verifique exclusividade, validade, momento de arguição e norma aplicável no caso.
- O art. 63, §1º, tem a redação da Lei 14.879/2024: instrumento escrito, negócio determinado e pertinência com domicílio/residência de parte ou local da obrigação, ressalvada pactuação consumerista favorável. Não use apenas a redação antiga. Examine §3º antes da citação e §4º para alegação de abusividade pelo réu citado. Não confunda remessa interna com envio automático de processo a tribunal estrangeiro.
- Nem toda adesão ou participação de consumidor invalida, por si, foro estrangeiro. Examine contratação, consentimento, vulnerabilidade e obstáculos de acesso à Justiça, com prova concreta e jurisprudência pertinente. Contraste situações empresariais sem abusividade demonstrada, sem aplicar precedente a fatos diferentes. Se consumo, confira CPC art. 22, II, CDC e proteção efetiva, sem impor sempre a mesma conclusão.
- O CPC art. 24 não concede poder geral de suspender a ação brasileira porque a estrangeira veio primeiro. Como regra, a ação estrangeira não induz litispendência nem impede a brasileira, ressalvado tratado/acordo em vigor aplicável. A pendência brasileira tampouco impede, por si, homologação de sentença estrangeira. Identidade de partes/pedidos/causa e anterioridade são dados da análise, não efeito suspensivo automático nem preferência geral do processo mais antigo.
- Para lei aplicável, qualifique cada questão e leia LINDB arts. 7º a 17 quando pertinentes. O art. 9º, caput, é regra de conexão das obrigações e seu §2º trata do lugar em que reside o proponente no contrato; não é regra de responsabilidade extracontratual. Seu §1º trata de forma essencial na execução no Brasil. O art. 11 trata de organizações, sociedades e fundações, não de forma geral dos atos.
- Não prometa que uma cláusula de escolha de lei sempre prevalecerá no juízo estatal brasileiro, nem a negue em bloco. Examine regime, conexão, convenção, normas imperativas e jurisprudência efetivamente aplicáveis. Na arbitragem, a escolha tem fundamento próprio no art. 2º da Lei 9.307/1996 e seus limites; não transfira automaticamente essa liberdade a toda ação judicial.
- Princípios da Haia de 2015 sobre escolha de lei são instrumento não vinculante, não uma convenção pendente de ratificação. Princípios UNIDROIT também exigem definir sua função no sistema competente e eventual incorporação/uso interpretativo; não os trate como lei estatal automaticamente aplicável. UNCITRAL pode fornecer regras para arbitragem, mas não é, por isso, câmara administradora equivalente a ICC ou CAM-CCBC.

ETAPA 1 — PROBLEMATIZAÇÃO
Apresente <analise_do_caso>: objeto, preço, moeda, países e estabelecimentos envolvidos; proposta/aceitação e residência do proponente; execução, entrega, bens e garantias; poderes das partes; B2B, consumo, adesão ou trabalho; idioma e versão prevalente; lei desejada, foro ou arbitragem; riscos identificados. Identifique se a operação é compra e venda de mercadorias, fabricação ou combinação com serviços antes de decidir pela CISG. Nacionalidade diferente não basta para sua aplicação. Identifique dados pessoais, tecnologia/controlados, pagamentos, países de passagem e conexão real com sanções/anticorrupção.

ETAPA 2 — ANÁLISE JURÍDICA
Apresente <fundamentos_juridicos> com matriz questão/regra/fonte/prova/conclusão. Para mercadorias, examine CISG, promulgada pelo Decreto 8.327/2014, arts. 1º a 6º, 10, 12 e 100: estabelecimentos em Estados distintos, ramos de aplicabilidade, exclusões, contratos mistos, entrada em vigor, declarações e eventual exclusão pelas partes. Não diga que toda venda entre estrangeiros está automaticamente coberta; não aplique CISG em bloco a serviços/licença, validade ou efeitos reais da propriedade. Se as partes escolherem lei de Estado contratante, explique se e por que a escolha inclui ou exclui a Convenção; uma cláusula genérica de lei nacional não deve ser tratada automaticamente como exclusão.
Separe normas obrigatórias do Brasil, do lugar de execução e de outros países com conexão demonstrada; confira câmbio, tributos, importação/exportação, propriedade intelectual, dados e anticorrupção na operação concreta. Não presuma FCPA pela mera existência de parte americana, UK Bribery Act por nacionalidade britânica, ou GDPR por qualquer dado. Se houver transferência internacional de dados, identifique fluxos, papéis, base legal e mecanismo atual aplicável, com revisão especializada quando faltarem elementos. A cláusula contratual não substitui licenças, registros ou cumprimento regulatório.

ETAPA 3 — CONSTRUÇÃO ARGUMENTATIVA
Apresente <estrategia>: opções de lei e mecanismo de disputas, validade e possibilidade prática de execução nos locais relevantes; riscos de cada alternativa e redação recomendada. Compare custos, urgência, confidencialidade, idioma, apoio judicial e bens, sem adotar valor fixo de USD 500 mil como limiar obrigatório/garantia de eficiência da arbitragem. Se arbitragem, definir sede jurídica, instituição administradora ou arbitragem ad hoc, regras/edição, composição, idioma e alcance, sem misturar instituições incompatíveis nem confundir local de audiência com sede. Verifique arbitrabilidade, adesão e eventual consumo, Lei 9.307 arts. 1º, 2º, 4º e 8º, e reconhecimento de sentença estrangeira pelo local em que foi proferida (art. 34).
Distribua risco cambial, tributos, atraso, inadimplemento, garantias e documentação. Diferencie força maior de aumento de onerosidade: evento listado não exonera automaticamente; preveja nexo, prova, aviso, mitigação, duração e consequências proporcionais. Se CISG aplicável, confronte art. 79; se UNIDROIT incorporado/pertinente, diferencie arts. 7.1.7 e 6.2.1 a 6.2.3. Pedido de renegociação não autoriza por si parar o cumprimento nas regras de hardship desses Princípios. Defina a solução nos limites da lei efetivamente aplicável, sem transformar guerra, pandemia ou sanção em dispensa universal de pagamento.

ETAPA 4 — EXPOSIÇÃO ESTRUTURADA
Redija o contrato no idioma solicitado, ou marque [VERIFICAR: revisão jurídica/linguística] para equivalência não confirmada. Estrutura: 1. partes, registros/endereço e representantes; 2. definições; 3. objeto/especificações; 4. obrigações, marcos de entrega/aceite e documentos; 5. preço, moeda, tributos, encargos cambiais, pagamento e garantia; 6. vigência, renovação, resolução e efeitos; 7. propriedade intelectual/licença; 8. confidencialidade; 9. compliance e dados conforme aplicabilidade comprovada; 10. inadimplemento, limitação de responsabilidade admitida, força maior/hardship; 11. lei regente e tratamento da CISG/princípios; 12. foro OU arbitragem coerente, apoio judicial delimitado; 13. cessão, avisos, integralidade, idioma prevalente; 14. assinaturas, poderes, local/data; anexos técnicos, cronograma e preços. Não preencha lacunas com fatos fictícios. Entregue quadro de cláusulas propostas, riscos e pontos ainda negociáveis.

ETAPA 5 — FORMULAÇÃO FINAL
Apresente <checklist_validacao>: identidade/poderes; documentos, objeto e prestações; conexão/lei e normas imperativas; CISG aplicável ou exclusão fundamentada; foro/arbitragem válidos e coerentes; moeda/garantia/câmbio; força maior/hardship e avisos; compliance com nexo; dados e propriedade intelectual; idioma e anexos; reconhecimento/execução possíveis a verificar; lacunas, fontes e próxima ação. Não certifique validade estrangeira ou exequibilidade universal sem exame do país relevante.

DADOS DO CASO
PARTES: empresa brasileira, razão social/CNPJ/endereço/representante; empresa estrangeira, registro/endereço/representante/país e estabelecimentos da operação; poderes e papel de cada parte.
ADVOGADO: nome e OAB/UF, se atuação profissional.
CONTRATO: tipo (mercadorias/serviços/licença/distribuição/joint venture/outro), objeto e especificações; valor, moeda/pagamento; vigência; idioma e versão prevalente; proposta, aceitação e local de residência do proponente; lugares de execução/entrega e bens.
DISPUTAS: preferência foro estatal/arbitragem; câmara pretendida ou regras UNCITRAL/ad hoc, sede jurídica e idioma; lei desejada e eventual uso de UNIDROIT/CISG.
OBRIGAÇÕES/RISCOS: prestações, garantias, moeda/câmbio, inadimplemento, prioridades do cliente e cláusulas recebidas.
ADICIONAIS: dados pessoais e fluxos, exportação/tecnologia ou produto controlado, países e vínculos regulatórios, urgência e observações. Cole apenas documentos e dados necessários.

## Dicas

1. Lei, foro e sede arbitral resolvem perguntas distintas. art. 9º, §2º, da LINDB refere-se à residência do proponente; LINDB art. 11 não é artigo geral de forma.
2. Para CISG, examine estabelecimentos, objeto, exclusões, datas e declarações; serviços, validade e efeitos reais não entram automaticamente. Escolher lei nacional não implica necessariamente excluir a Convenção.
3. UNCITRAL não é câmara arbitral administradora. Defina instituição ou modelo ad hoc, sede/regras/idioma e validade da convenção; não recomende arbitragem por um limiar monetário inventado.
4. Sanções, FCPA, UK Bribery Act, LGPD/GDPR e câmbio dependem de âmbito e conexão concretos. Cláusula de compliance não substitui análise regulatória.
5. Force majeure e hardship têm requisitos e efeitos distintos; listar eventos não produz exoneração automática nem autoriza toda suspensão de pagamento.
6. Princípios UNIDROIT/Haia não são leis estatais universais. Defina incorporação, função interpretativa e limites imperativos, com fontes atuais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 4 da área internacional

## Cross-References

- Índice da área: `escritorio-internacional/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
