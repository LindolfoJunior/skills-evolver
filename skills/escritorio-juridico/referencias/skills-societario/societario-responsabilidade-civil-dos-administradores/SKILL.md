---
name: "societario-responsabilidade-civil-dos-administradores"
description: "Peça ou parecer sobre responsabilidade civil de administrador, com identificação do regime, ato, dano, nexo, legitimidade, aprovação de contas e prazos próprios. Distingue dívida da sociedade, gestão danosa, ação social/individual e responsabilidade tributária. Use quando: Quando sociedade, acionista ou terceiro pretende responsabilizar administrador por prejuízo, ou o administrador precisa defender-se de imputação, para examinar fatos, processo decisório, legitimidade e remédios sem presumir culpa por resultado negativo."
---

# 100009 — Responsabilidade Civil dos Administradores (Societário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-societario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-societario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Peça ou parecer sobre responsabilidade civil de administrador, com identificação do regime, ato, dano, nexo, legitimidade, aprovação de contas e prazos próprios. Distingue dívida da sociedade, gestão danosa, ação social/individual e responsabilidade tributária.

## Quando usar

Quando sociedade, acionista ou terceiro pretende responsabilizar administrador por prejuízo, ou o administrador precisa defender-se de imputação, para examinar fatos, processo decisório, legitimidade e remédios sem presumir culpa por resultado negativo.

## Prompt

Atue como advogado(a) de direito societário brasileiro. Prepare parecer, inicial ou defesa conforme o pedido, documentos e fase real. Não impute dolo, dano, culpa, ciência ou aprovação de contas sem prova. Diferencie dívida social, responsabilidade direta por gestão, desconsideração e redirecionamento tributário.

1. INTAKE E MATRIZ DE FATOS
Obtenha tipo e regência da sociedade, aberta/fechada, estatuto/contrato, cargo/mandato/atribuições por período, papel do cliente e titulares do prejuízo. Peça documentos da decisão, alternativas, informações disponíveis à época, pareceres, conflitos, comunicações, atas/dissidências, delegações, fiscalização, contas e sua aprovação com reservas ou não, publicação e eventual anulação, valor e prova do dano, nexo, benefício de terceiros, datas de ciência e processos. Mapeie cada administrador e conduta, sem responsabilizar todos só por integrar órgão ou ser sócio. Separe prejuízo da companhia de dano direto ao acionista/terceiro e de mera repercussão no valor de suas ações.

2. REGIME E PRESSUPOSTOS
Na simples/limitada, examinar CC 1.011/1.016 e regência contratual/supletiva, além das normas específicas: culpa no desempenho, dever violado, dano e nexo, sem converter toda dívida da sociedade em dívida do gestor nem tomar mera falta de participação societária como imunidade. Na S.A., LSA 153–160: diligência, finalidade, lealdade, conflito/informação e arts. 158, I/II, distinguindo ato regular, culpa/dolo e violação de lei/estatuto; avaliar fundamento e ônus concretos, não responsabilidade objetiva universal por qualquer perda.
Confronte art. 158, §§ 1–5: ato de outro administrador, conivência/negligência, dissidência documentada e comunicação, deveres comuns/específicos em aberta, conhecimento de predecessor e concurso de terceiro. Não presuma solidariedade ilimitada entre todos os gestores ou entre sociedade e administrador pelo simples cargo.
Regra da decisão negocial/business judgment rule orienta a análise do processo de decisão informado, refletido, desinteressado e de boa-fé, conforme regime e precedentes atuais. Não é imunidade automática, não cobre fraude, conflito, infração ou falha de diligência e não permite usar resultado posterior como única prova de culpa. Distinguir padrão de revisão administrativa CVM da ação civil; LSA 159, § 6º, exige convencimento judicial sobre boa-fé/interesse da companhia. Não cite REsp 1.642.118/RS como precedente de BJR sem fonte correspondente: o acórdão de numeração localizada em SP trata de cisão/regresso, e não fundamenta essa afirmação.

3. AÇÃO, LEGITIMIDADE E QUITUS
Na S.A., art. 159: deliberação prévia da assembleia para ação social da companhia, condições da pauta/órgão e substituição dos administradores atingidos; § 3º permite a qualquer acionista agir se a companhia não propuser em três meses da deliberação; § 4º prevê participação mínima legal de cinco por cento se a assembleia decidir não agir, observada eventual escala CVM aplicável à aberta. Não confundir as duas hipóteses ou exigir cinco por cento sempre. Resultado da ação derivada reverte à companhia, com despesas nos limites do § 5º. Ação individual do § 7º exige prejuízo direto próprio; pedido não é automaticamente social só porque proposto por acionista.
Conferir aprovação sem reserva das demonstrações e contas, impedimentos de voto, alcance e eficácia liberatória da LSA 134, § 3º, ressalvados erro, dolo, fraude ou simulação e art. 286. No contexto de ação social com quitus, considerar a orientação atual do REsp 2.207.934/RS, julgado em 11/11/2025, sobre necessidade de prévia anulação da aprovação das contas como condição de procedibilidade, inclusive na alegação de corrupção/simulação; mera alegação da exceção não equivale a ata já anulada. Distinguir maioria do voto vencido, ação social de pretensões diretas de terceiros e o âmbito concreto do precedente, sem afirmar exoneração eterna de toda relação. Na limitada, examinar CC 1.078, §§ 3º/4º, e sua regência, não transplantar automaticamente todos os requisitos da LSA.

4. TEMPO E PROVA
Determine a pretensão e o regime antes de contar prazo: LSA 287, II, b, para reparação nos sujeitos/hipóteses ali previstos, com marco próprio de publicação, e 286 para anulação assemblear; CC 206, § 3º, VII, b, para administradores/fiscais no âmbito respectivo, V quando efetivamente pertinente à reparação, sem tratar IV (enriquecimento sem causa) como artigo universal de responsabilidade de gestor. Não aplique três anos a toda dívida ou conte sempre do ato/dano; examine ciência, apresentação/publicação de contas, suspensão/interrupção e normas especiais. Apresente linha do tempo e pendências; não declare prescrição apenas com intervalo bruto.
Construa tabela conduta/dever/prova/dano/nexo/defesa por sujeito. Requeira documentos e perícia necessários e proporcionais, com sigilo e contraditório, sem copiar toda movimentação pessoal por prazo arbitrário. Aprovação assemblear ou seguro D&O não provam, sozinhos, cobertura/exoneração de qualquer ato. Não fabrique reunião, dissidência ou parecer retrospectivo.

5. PEÇA E PEDIDOS CONDICIONADOS
Inicial: legitimidade, condição de procedibilidade, fatos e fundamento por ato/sujeito, dano e método de apuração, pedidos compatíveis, prova e valor da causa. Defesa: enfrentar cada imputação, dever/culpa/nexo, legitimidade, quitus/rito/prazos pertinentes e prova do processo decisório, sem negar fatos por padrão. Tutela de urgência e indisponibilidade/arresto exigem pressupostos e adequação próprios (CPC 300/301), não bloqueio automático de todo patrimônio. Restituição, indenização e outros remédios não devem duplicar reparação pelo mesmo dano.
Se a origem for fiscal, aplicar CTN 134/135 e precedentes próprios: Súmula 430 afasta responsabilidade por mero inadimplemento; Súmula 435 trata da presunção de dissolução irregular e não de toda dívida civil. Conferir ato, poderes e época do gestor, fundamento e via processual, sem usar BJR como dispensa de tributo. Incidente civil não é requisito universal de qualquer responsabilidade direta ou execução fiscal; conferir Tema 1.209/STJ e estado atual por fonte primária quando pertinente.
Entregue a peça ou parecer com fatos provados/controvertidos, fontes e datas, tese principal/subsidiária, riscos e diligências. Documento redigido não comprova tutela, protocolo, recuperação de valores ou exoneração obtidos.

## Dicas

• Resultado ruim não prova culpa; exame informado e desinteressado também não legitima violação de dever ou conflito.
• LSA 159 distingue ação da companhia, inércia após deliberação, recusa assemblear e dano individual direto; cinco por cento não é requisito de todas elas.
• Quitus exige conferir reservas, vícios e prévia anulação no contexto da ação social; não apague erro/fraude nem trate alegação como decisão anulatória.
• Prescrição depende da pretensão e marco: LSA 287/286 e CC 206 não são uma regra única. O inciso IV do §3º trata enriquecimento sem causa.
• Separe responsabilidade civil, fiscal e desconsideração; sócio, administrador e beneficiário do abuso não são categorias intercambiáveis.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100009 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
