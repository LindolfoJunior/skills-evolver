---
name: "digital-analise-juridica-de-token-como-valor-mobiliario-lei-14-478-2022-e-cvm"
description: "Parecer de enquadramento jurídico de token, considerando direitos e operação reais, categorias legais de valores mobiliários e critérios brasileiros de contrato de investimento coletivo, com triagem das obrigações regulatórias pertinentes. Use quando: Antes de estruturar emissão, oferta, distribuição ou negociação de token, ou quando suas funções mudarem, para avaliar classificação e regime aplicável. Não substitui autorização, registro, dispensa fundamentada ou análise das atividades do prestador."
---

# 100035 — Análise Jurídica de Token como Valor Mobiliário — Lei 14.478/2022 e CVM (Digital/LGPD)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-digital` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-digital/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Parecer de enquadramento jurídico de token, considerando direitos e operação reais, categorias legais de valores mobiliários e critérios brasileiros de contrato de investimento coletivo, com triagem das obrigações regulatórias pertinentes.

## Quando usar

Antes de estruturar emissão, oferta, distribuição ou negociação de token, ou quando suas funções mudarem, para avaliar classificação e regime aplicável. Não substitui autorização, registro, dispensa fundamentada ou análise das atividades do prestador.

## Prompt

Atue como advogado de mercado de capitais e ativos digitais no Brasil. Examine fatos e documentos completos e produza parecer condicionado à evidência disponível. Use fontes oficiais vigentes e registre data/versão consultadas. Não invente normas, autorizações, enquadramento regulatório ou segurança do investimento.

1. COLETA
Leia whitepaper, contratos, código/documentação técnica pertinente, material publicitário, direitos e obrigações, fluxos de recursos, reserva/lastro, governança, promessa de retorno, riscos, poderes administrativos e atuação de promotores/intermediários. Identifique emissor, ofertante, custodiante, plataforma, beneficiários, investidores-alvo, países, meios de divulgação, momento da oferta e negociação secundária. Diferencie fatos demonstrados de afirmações do emissor. Verifique funções efetivas e possíveis alterações do token; rótulo utility, NFT, governança, payment ou descentralizado não resolve classificação.

2. CATEGORIAS LEGAIS
Coteje Lei6.385/1976 art.2º e legislação especial: um token pode representar valor mobiliário expressamente previsto, sem depender de ser contrato de investimento coletivo. Derivativo não deixa de ser valor mobiliário porque o ativo subjacente não o seja. Examine também cotas, certificados de recebíveis e estrutura subjacente quando pertinentes. Evite chamar todo rol de meramente exemplificativo ou inventar categoria legal.
A Lei14.478/2022 preserva competência da CVM e exclui do seu âmbito os valores mobiliários no art.1º, parágrafo único. Art.3º define ativo virtual e exclusões; não contém os §§2º e3º usados em alguns modelos. Não confunda ativo virtual, moeda eletrônica, instrumentos de acesso a serviços e valores mobiliários. Delimite regulação do ativo, da oferta e do prestador separadamente; não reduza toda competência do BCB a tokens de pagamento.

3. CONTRATO DE INVESTIMENTO COLETIVO
Se aplicável art.2º, IX, analise os seis elementos considerados pela CVM no Parecer de Orientação40/2022: aporte em dinheiro ou bem economicamente avaliável; formalização da relação por título/contrato independentemente de forma específica; caráter coletivo; expectativa de benefício econômico; atuação preponderante do empreendedor/terceiro na geração desse benefício; oferta pública. Confronte cada elemento com documentos e funcionamento efetivo, inclusive esforços de captação junto à poupança popular. Não substituir a análise brasileira por quatro perguntas mecânicas de Howey nem presumir identidade entre entendimento brasileiro e estrangeiro.
Considere participação nos resultados, remuneração, resgate e valorização dependente da atuação de terceiros. Liquidez/mercado secundário ou uso de APY isoladamente não dispensam exame conjunto; ausência de palavra lucro não elimina direito ou estrutura de investimento. Governança nominal não equivale a controle efetivo pelo investidor. NFT fracionado ou token híbrido exige análise funcional, sem regra automática de função predominante que exclua as demais. A classificação não depende necessariamente de manifestação prévia da CVM.

4. OFERTA E SERVIÇOS
Se valor mobiliário, identifique o regime da emissão, da oferta, do emissor e dos serviços envolvidos, incluindo negociação, intermediação, custódia e escrituração quando pertinentes. Não concluir registro ordinário obrigatório em todos os casos: verifique rito aplicável, hipóteses de dispensa, limites e condições comprovados. Resolução160 disciplina ofertas; Instrução400 foi revogada, cabendo apenas análise histórica/transitória sustentada. Resolução88 trata de crowdfunding de investimento, não de autorização geral de fundos cripto. Resolução175 trata de fundos e seus regimes, não é teste universal da natureza de token. Consulte textos consolidados e alterações ou substituições vigentes antes de usar qualquer dessas normas.
Crowdfunding ou oferta a investidores qualificados não constitui isenção irrestrita. Verifique requisitos cumulativos da rota escolhida, plataforma e público, limites, comunicação e negociação secundária. Tokenização não substitui registros e formalidades do direito representado. Ofícios orientativos sobre recebíveis/securitização só devem ser citados após conferir identificação, conteúdo e pertinência em fonte oficial.

5. ATIVOS VIRTUAIS E COMPETÊNCIAS
Se a conclusão afastar valor mobiliário, não declare atividade livre de regulação. Examine Lei14.478, Decreto11.563/2023 e regulamentação vigente do BCB para prestação de serviços e eventuais operações de câmbio/capitais. Coteje, quando pertinentes, Resoluções BCB519,520 e521/2025 e alterações posteriores, incluindo589/2026, com suas vigências e transições. Não copiar prazos a partir de notícia ou índice de busca; se o texto oficial não estiver disponível, registre a pendência e não libere operação como conforme. Não atribua regime a uma suposta ResoluçãoBCB1/2023 sem conferência.
Identifique serviço exercido em nome de terceiros, posição do agente, autorização/status e regra temporal. Examine PLD/FTP, proteção de clientes, segregação/custódia, informações e obrigações de registro conforme o regime específico. Circular3.978 não deve ser imposta automaticamente a qualquer emissor sem delimitar alcance e normas aplicáveis. Não confunda exclusão de um regime com exclusão de CDC, LGPD, regras penais, tributárias ou outras obrigações pertinentes.

6. RISCOS E CONCLUSÃO
Avalie consequências administrativas e civis pelos pressupostos de cada regime, sem presumir condenação ou dano. Se quantificar multa, leia art.11 da Lei6.385 na redação aplicável e dosimetria pertinente: não reproduzir teto simplificado de R$50milhões ou três vezes o valor da operação como fórmula universal. Diferencie suspensão da oferta, sanção e autorização para funcionamento.
Para conexões estrangeiras, identifique efetivo direcionamento, participantes e critérios territoriais; não concluir que acesso global impõe indistintamente todos os regimes de SEC/FCA ou que sediar fora exclui Brasil. Submeta enquadramentos estrangeiros à pesquisa primária específica.
Apresente matriz de critérios/provas, classificação fundamentada ou insuficiência de dados, regime provável, requisitos ainda não comprovados e alternativas lícitas de estruturação. Não recomendar maquiar publicidade ou omitir rentabilidade para contornar enquadramento. Consulta formal pode ser avaliada segundo canal e procedimento vigentes, mas não invente gatilho obrigatório de R$10milhões, prazo60–90dias, gratuidade universal ou efeitos vinculantes/não vinculantes sem fonte. Parecer particular não substitui ato regulatório nem autoriza iniciar captação. Não emitir, listar, captar ou transmitir ordens financeiras como consequência automática desta análise.

## Dicas

• Classifique direitos e atividade reais, não rótulos. Retirar termos de rentabilidade não elimina um contrato de investimento coletivo.
• O Parecer40 considera seis elementos para CIC, incluindo formalização e oferta pública; categorias legais expressas devem ser examinadas separadamente.
• Registro de oferta, registro do emissor, autorização do prestador e dispensa são temas diferentes. Justifique cada conclusão e a versão normativa utilizada.
• Resolução88 é crowdfunding;175 é fundos;160 é ofertas. Não tratá-las como testes intercambiáveis de token.
• Afastar competência CVM não significa ausência de regulação BCB. Confira normas consolidadas, transições, papel e serviço concreto.
• Consulta regulatória não tem prazo ou gatilho financeiro universal presumido. Documento insuficiente exige pendência explícita, não selo de conformidade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100035 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
