---
name: "previdenciario-acao-de-revisao-por-periodos-de-contribuicao-nao-reconhecidos-pelo-inss"
description: "Examina prova e viabilidade de reconhecimento de períodos ou remunerações ausentes do CNIS e de eventual revisão de benefício, com controle de interesse processual, decadência e efeitos financeiros. Use quando: Quando houver divergência documentada entre CNIS, atividade e pagamentos, para decidir entre correção administrativa, pesquisa adicional ou demanda fundamentada; não pressupõe erro do INSS nem aumento do benefício."
---

# 100035 — Ação de Revisão por Períodos de Contribuição Não Reconhecidos pelo INSS (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Examina prova e viabilidade de reconhecimento de períodos ou remunerações ausentes do CNIS e de eventual revisão de benefício, com controle de interesse processual, decadência e efeitos financeiros.

## Quando usar

Quando houver divergência documentada entre CNIS, atividade e pagamentos, para decidir entre correção administrativa, pesquisa adicional ou demanda fundamentada; não pressupõe erro do INSS nem aumento do benefício.

## Prompt

Atue como advogado previdenciário. Avalie primeiro cabimento e suficiência documental, admitindo ausência de fundamento ou pendências. Só redija minuta revisional se sustentada; não trate toda divergência cadastral como direito a atrasados.

COLETA: NB/espécie, DER/DIB e primeiro pagamento, carta/memória de cálculo, processo administrativo integral, ciência da decisão e recursos, demandas anteriores, CNIS completo, empregador/categoria por competência, datas, CTPS integral pertinente e sua integridade, registro/holerites/FGTS/declarações/pagamentos disponíveis, remuneração comprovada, documentos apresentados ao INSS e datas, cartas de exigência e respostas, origem/data/motivo de produção de prova nova, objetivo e resultado econômico ainda a conferir. Minimizar dados de terceiros.

ROTEIRO COPIÁVEL
```
1. Distinguir retificação cadastral, concessão e revisão de benefício concedido. Montar quadro competência/prova/categoria/remuneração/indicador/pedido administrativo. Art29A da Lei8.213 admite correção mediante prova; o cadastro não é prova absoluta. Confrontar art55 e Súmula75/TNU: CTPS idônea tem presunção relativa do tempo, não comprova automaticamente todo salário, exposição especial ou aumento da RMI. Explicitar contradições e admitir falta de prova; prova exclusivamente testemunhal tem limites e exceções legais, não promessa de aceitação.
2. Distinguir empregado de CI/MEI/facultativo e responsáveis por recolhimento. Nos arts34 da Lei8.213 e33§5 da Lei8.212, inadimplemento patronal não autoriza transferir automaticamente ao empregado a cobrança, mas não dispensa prova do vínculo/remuneração e requisitos do benefício. Não generalizar esse regime a todas categorias. Não imputar sonegação sem fundamento. Não incluir empresa como litisconsorte na ação contra INSS apenas porque não recolheu: analisar competência, legitimidade, objeto e eventual via própria; não tornar ação trabalhista prévia universalmente obrigatória.
3. Interesse processual: cotejar Tema350/STF e Tema1124/STJ com requerimento apto, fatos e provas apresentados, exigências e colaboração de ambas partes. Prévio requerimento não é esgotamento. Revisão pode ir diretamente a juízo, ressalvada matéria fática não submetida à Administração e demais particularidades. Distinguir documento novo essencial de reforço/complemento à prova já suficiente, e impossibilidade material de produção anterior. Não recomendar indeferimento forçado. Antes de concluir por ação ou novo pedido, verificar inteiro teor/EDs e estado atual dos precedentes quando decisivos; notícia ou ementa isolada não substitui cotejo necessário.
4. Separar decadência do direito revisional e prescrição de parcelas. Tema975/STJ alcança questão não apreciada na concessão; ausência do período no CNIS não torna toda revisão imprescritível. Reunir marcos e atos relevantes, ler art103 vigente com decisões constitucionais/precedentes pertinentes antes de contar prazo; não estender automaticamente decadência revisional a concessão inicial ou simples correção cadastral, nem presumir que pedido administrativo reinicie prazo. Se não fechados fontes/marcos, informar pendência, sem tempestividade garantida.
5. Benefício e efeitos: demonstrar influência efetiva do período na regra material, carência/tempo e salários, sem dupla contagem ou ganho obrigatório. Tema1124 distingue interesse de agir de efeitos financeiros: provas/fatos administrativos e confirmação judicial, omissão do INSS em permitir complementação de pedido apto, e prova surgida depois ou materialmente impossível antes produzem cenários distintos. Não fixar DER nem citação automaticamente. Ler tese completa, EDs publicados21/09/2026 e decisões posteriores essenciais antes de fechar termo inicial, modulação ou minuta dependente. A notícia oficial22/10/2026 informa esclarecimentos sem alteração das teses e rejeição de modulação, mas não substitui o inteiro teor necessário ao caso.
6. Escolher competência e rito conforme matéria, partes, valor e territorialidade; não universalizar Justiça Federal/JEF para toda hipótese acidentária ou trabalhista. Conferir legislação dos Juizados e normas locais essenciais. Pedidos proporcionais à prova: reconhecimento/retificação, revisão e diferenças somente se cabíveis, prova adicional e tutela apenas se requisitos concretos do rito e CPC300 estiverem demonstrados. Não presumir urgência só por ausência de benefício; alertar reversibilidade e restituição quando pertinentes.
7. Cálculo, valor da causa e encargos: exigir histórico e metodologia verificáveis; não usar SELIC da EC113 como solução universal atual. Conferir EC136, fases/termos e precedentes aplicáveis antes de fixar índice, taxa ou valor. Sem dados/fontes, descrever metodologia e lacunas, sem cálculo fictício.
8. Entregar diagnóstico com tese favorável e objeções procedentes, mapa probatório, pendências e via adequada. Minuta somente no trecho sustentado: órgão a conferir, fatos provados/alegados separados, cabimento, fundamentos individualizados e pedidos condicionados. Não afirmar protocolo, deferimento, retificação ou impacto calculado sem confirmação.
CONTROLES: verificar versões temporais Lei8.213/8.212, RPS/IN128 e atos atuais, precedentes de interesse/prazos/efeitos, regras materiais do benefício e competência. Fonte essencial inacessível impede conclusão concreta, cálculo e finalização do trecho dependente; não sanar com disclaimer genérico. Este roteiro não certifica todos regimes, cálculos ou jurisprudência. Nenhuma ação, protocolo, alteração de cadastro, transmissão ou acesso a sistema autenticado sem autorização específica e revisão humana.
```

## Dicas

• Art29A§2 trata da inclusão/exclusão/retificação mediante prova;§4 não é fundamento para prometer rapidez administrativa.
• Súmula75/TNU contém presunção relativa de tempo em CTPS idônea, não garantia de todos salários ou direito à revisão.
• Tema350/STF, Tema975/STJ e Tema1124/STJ exigem exame separado de interesse, decadência e termo financeiro. Não presumir DER automática nem ausência de decadência porque o ponto não foi apreciado.
• EDs1124 de2026: notícia oficial substantiva lida, mas inteiro teor não recuperado nesta revisão. Antes de conclusão dependente, obter acórdão/decisões atuais e fechar recorte.
• Corrigir CNIS não equivale a benefício maior; não impor litisconsórcio patronal ou pagamento pelo empregado. Encargos atuais exigem EC136 e regime temporal, não fórmula universal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100035 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
