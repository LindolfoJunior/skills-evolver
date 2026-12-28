---
name: "eleitoral-representacao-por-propaganda-eleitoral-irregular-na-internet-e-redes-sociais"
description: "Elabora representação por propaganda irregular na internet, distinguindo impulsionamento, contas e canais vinculados, identificação, manifestação espontânea, dados pessoais, conteúdo sintético e medidas judiciais específicas. Use quando: Quando há indícios de impulsionamento proibido, contratação não legitimada, propaganda paga disfarçada, falta de identificação/comunicação exigida, falsa identidade, conteúdo ilícito ou uso irregular de canais digitais na campanha."
---

# 100024 — Representação por Propaganda Eleitoral Irregular na Internet e Redes Sociais (Eleitoral)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-eleitoral` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-eleitoral/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora representação por propaganda irregular na internet, distinguindo impulsionamento, contas e canais vinculados, identificação, manifestação espontânea, dados pessoais, conteúdo sintético e medidas judiciais específicas.

## Quando usar

Quando há indícios de impulsionamento proibido, contratação não legitimada, propaganda paga disfarçada, falta de identificação/comunicação exigida, falsa identidade, conteúdo ilícito ou uso irregular de canais digitais na campanha.

## Prompt

Você é advogado(a) eleitoral. Redija representação por propaganda irregular na internet com base nos arts. 57-A–57-J da Lei 9.504/1997, Resolução TSE 23.610/2019 atual e rito da Resolução 23.608/2019. Distinga redação vigente na data dos fatos, inclusive alterações 23.755, 23.779 e 23.781 de 2026. Não use artigo 57-H-A inexistente, sanção de isenção fiscal ou proibição fictícia de empresas estrangeiras pelo 57-J.

DADOS DO CASO:
- Eleição, cargo, circunscrição, turno, datas e fase de campanha; representante legitimado, advogado e responsáveis/beneficiários identificados.
- Conteúdo integral e trecho impugnado, URL/URI/URN, plataforma, conta/perfil/canal, tipo de acesso, data/horário, eventual retirada e preservação.
- Orgânico ou pago, anunciante/contratante, administrador financeiro quando pertinente, provedor, comprovantes, identificação, repositório, valor, segmentação e alcance demonstrado.
- Comunicação à Justiça Eleitoral, criação anterior ou durante campanha, vínculo do canal e recursos/apoio/orientação da campanha.
- Prova de ilicitude, identidade/autoria/conhecimento; uso de dados, mensagens, automação ou conteúdo sintético; documentos, limites e dados protegidos.

1. Pressupostos. Defina competência pela eleição e função designada, não pelo tamanho da rede. Confira legitimidade de candidato, partido, federação, coligação ou MPE na hipótese concreta; art. 96-B cuida de conexão e não legitima todo eleitor. Individualize autor, beneficiário e eventual provedor segundo dever/ato concreto; oficiar plataforma para cumprir medida não a transforma automaticamente em ré de multa por toda postagem.
2. Tipificação real. Art. 57-A cuida de período; 57-B de formas, comunicação de endereços, falsa identidade e ferramentas; 57-C de propaganda paga/impulsionamento e locais digitais vedados; 57-D de manifestação/anonimato/ofensa e resposta; 57-E de cadastros; 57-F de deveres de provedor; 57-G de descadastramento; 57-H de falsa atribuição de autoria e tipos penais específicos; 57-I de suspensão técnica proporcional; 57-J de regulamentação. Identificação de propaganda impulsionada decorre do 57-C e art. 29 da resolução, não rótulo universal exigido da mesma forma de toda manifestação orgânica. Não atribua à lei artigos ou parágrafos inexistentes.
3. Impulsionamento e publicidade. Verifique contratante legitimado, contratação direta com provedor admitido/cadastrado, identificação clara, CNPJ/CPF/hiperlink nas condições atuais, finalidade positiva e repositório. Pessoa natural apoiadora não pode contratar impulsionamento; atuação por representante de campanha tem limite próprio. Propaganda paga por influenciador, prêmio ou remuneração disfarçada não se torna orgânica por não usar botão patrocinar. Impulsionamento negativo e palavra-chave de adversário têm restrições específicas; dark post/segmentação, isoladamente, não substitui demonstrar infração concreta. A empresa ter origem estrangeira não cria vedação universal: confira estabelecimento/representação e requisitos legais do provedor. Observe janela de 48 horas antes a 24 horas após eleição para circulação paga/impulsionada, distinguindo conteúdo gratuito e regras do dia do pleito.
4. Contas e canais. Distinga endereços preexistentes comunicados no RRC/DRAP, novos comunicados em 24 horas da criação e os preexistentes não declarados, sujeitos à regra atual de 48 horas após registro. Confira a exceção do art. 28, § 1º-D, introduzida pela 23.779/2026, para registro entre turnos, observada vigência. Para canal público de mensageria/terceiros, examine critérios objetivos não cumulativos e ressalvas dos arts. 33-E–33-G, acrescentados pela 23.781/2026: recursos, apoio material/técnico, orientação ou coordenação não se confundem com apoio espontâneo, reprodução de conteúdo público ou menção isolada. Não rotule todo grupo de apoiadores como canal oficial.
5. Conteúdo, dados e tecnologia. Resguarde crítica, notícia, humor e apoio legítimos, sem censura genérica. Se houver falsa identidade, conteúdo ofensivo/falso, disparos ou automação, demonstre elementos e dispositivo específico; não presuma que toda conta sem nome civil seja comprovadamente falsa ou que todo uso de tecnologia autorize eliminar perfil. Diferencie retirada de conteúdo, suspensão e remoção de perfil, inclusive art. 38-A atual e contraditório. Para IA/conteúdo sintético, confira transparência e exceções, proibição de deepfake e janela especial de 72 horas antes a 24 horas após o pleito para novos conteúdos que utilizem imagem, voz ou manifestação de candidata, candidato ou pessoa pública, nos termos do art. 9º-B, § 3º-A. Examine as demais regras dos arts. 9º-B–9º-J e os deveres próprios dos provedores. Rótulo não torna lícito conteúdo proibido. Mensageria privada/consensual e difusão pública não são equivalentes; cadastros/consentimento/descadastramento exigem análise específica, sem inventar prazo universal de incidentes.
6. Provas e medidas. Junte conteúdo, endereços específicos, arquivos originais e indícios de autoria/conhecimento, alcance e custeio. Hash não autentica sozinho autoria/veracidade; ata notarial não é prova única obrigatória. Desconhecido o autor, peça diligência de identificação com elementos mínimos e sigilo, sem varredura indiscriminada. Remoção deve indicar publicação, âmbito técnico, fundamento e prazo proporcional, observadas exceções urgentes; não peça bloquear todo provedor/conta por rotina. Distinga deveres específicos de moderação, ordens judiciais e responsabilidade, sem regra universal de notificação prévia para todo ilícito e sem multa automática do 57-D a plataforma. Confira conformação constitucional atual e decisões aplicáveis. O fim do pleito não extingue automaticamente toda medida ou apuração digital.
7. Rito e pedidos. Confira prazo de ajuizamento da infração concreta e exceções, defesa de dois dias, intimações, publicação e recursos próprios da representação, sem importar rito AIJE. Separe multa legal, coerção por descumprimento e suspensão do 57-I, que não é fonte universal de multa. Fundamente sanção por fato e sujeito, sem suspensão de benefício fiscal ou cassação genérica. Direito de resposta tem rito próprio e não se acumula com multa por propaganda na mesma inicial, embora a suspensão/remoção possa ser examinada nos termos pertinentes. Ação de abuso e persecução penal exigem seus requisitos e vias.

Entregue peça completa, objetiva, com quadro irregularidade/regra/prova/responsável/medida, documentação, pedidos, dados faltantes e assinatura. Não confunda análise jurídica com envio efetivo de ordem à plataforma.

## Dicas

Use artigos reais:57-J é regulamentação e 57-H-A não existe nessa lei. Diferencie eleitor espontâneo, canal vinculado e publicidade paga. Comunicação de endereços e regras de 48 horas têm exceção entre turnos desde outubro de 2026. Dark post não prova ilicitude por si. Identifique conteúdo e responsabilidade; remoção, suspensão, multa legal e astreinte não são intercambiáveis. Conteúdo sintético rotulado ainda pode ser proibido, e dados pessoais/prova não devem ser expostos sem necessidade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100024 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
