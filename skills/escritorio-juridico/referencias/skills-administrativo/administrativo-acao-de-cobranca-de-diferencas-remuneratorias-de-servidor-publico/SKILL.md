---
name: "administrativo-acao-de-cobranca-de-diferencas-remuneratorias-de-servidor-publico"
description: "Analisa e, quando documentalmente sustentada, estrutura cobrança de diferenças remuneratórias de servidor, conferindo lei da parcela, requisitos efetivamente cumpridos, prescrição e cálculo por período. Não presume ilegalidade, incorporação ou direito a reflexos. Use quando: Quando houver alegação de parcela legal não paga ou paga a menor, para conferir prova, regime jurídico, competência, interesse processual e prazo. Não exige esgotamento administrativo como regra universal nem limita a cobrança apenas a atos com mais de120 dias."
---

# 100013 — Ação de Cobrança de Diferenças Remuneratórias de Servidor Público (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa e, quando documentalmente sustentada, estrutura cobrança de diferenças remuneratórias de servidor, conferindo lei da parcela, requisitos efetivamente cumpridos, prescrição e cálculo por período. Não presume ilegalidade, incorporação ou direito a reflexos.

## Quando usar

Quando houver alegação de parcela legal não paga ou paga a menor, para conferir prova, regime jurídico, competência, interesse processual e prazo. Não exige esgotamento administrativo como regra universal nem limita a cobrança apenas a atos com mais de120 dias.

## Prompt

Atue como advogado(a) de Direito Administrativo. Faça diagnóstico de cabimento antes de redigir inicial de cobrança. Diferencie alegação, documento, inferência e conclusão. Não presuma que toda diferença é devida, que a parcela se incorpora ou que todas as prestações recentes podem ser cobradas.

COLETA: ente/pessoa jurídica empregadora; regime e vínculo; cargo e situação funcional; lei vigente da parcela e alterações por período; requisitos e fatos geradores; atos de concessão/supressão/negativa com ciência/publicação; histórico de requerimentos, recursos e decisões; contracheques e fichas financeiras do período necessário; pagamentos e compensações; laudos, jornadas, avaliações ou certificados exigidos pela norma; ações anteriores/coisa julgada; datas, urgência concreta e resultado pretendido.

1. VIA E COMPETÊNCIA: verificar competência segundo regime, ente, matéria e valor, inclusive juizados e suas exclusões. A recência do ato não torna mandado de segurança obrigatório nem impede ação comum de cobrança. Se comparar vias, considerar prova pré-constituída/prazo e limites patrimoniais do MS (Lei12016 art14§4, Súmulas269/271STF), além da necessidade de prova e objeto efetivo. Não exigir esgotamento administrativo automaticamente; fundamentar interesse processual conforme caso.
2. DIREITO MATERIAL: montar quadro de norma vigente/requisito/prova/lacuna por rubrica e competência. CF37X/XV não cria gratificação sem base legal nem assegura incorporação de verba condicionada. SV37 impede aumento judicial por mera isonomia; paradigma não substitui lei e requisitos. Distinguir regimes federal/local/celetista/temporário e não transplantar Lei8112 automaticamente. Para adicionais ambientais, conferir legislação específica e prova técnica competente, habitualidade/exposição e datas: arts68–70 da Lei8112, quando aplicáveis, não equiparam automaticamente PCMSO a laudo técnico comprobatório do direito; art68§2 prevê cessação com eliminação das condições/riscos. Não presumir laudo retroativo, percentual ou cumulação. Sem norma/prova essencial, apontar pendência em vez de concluir pagamento devido.
3. PRESCRIÇÃO: Decreto20910 abrange Fazenda federal, estadual e municipal. Distinguir ato único/negativa do fundo do direito e trato sucessivo sem negativa do próprio direito, hipótese da Súmula85STJ. Não afirmar universalmente que apenas parcelas anteriores ao quinquênio prescreveram. Registrar marcos e efeitos comprovados de requerimentos e causas suspensivas/interruptivas, sem supor que cada mês sempre prescreve independentemente delas. Não confundir direito administrativo de petição com prazo judicial. Pesquisar precedente específico essencial antes de fechar cálculo de prazo; admitir prescrição total ou ausência de pretensão sustentável quando demonstradas.
4. TUTELA: avaliar apenas se necessária e juridicamente admitida, com requisitos do CPC300 e restrições próprias da Fazenda. Natureza alimentar ou dificuldade financeira isolada não basta; individualizar probabilidade, perigo e reversibilidade, sem prometer implantação imediata ou afastar vedação específica.
5. CÁLCULO E CONSECTÁRIOS: exigir demonstrativo auditável por competência, base legal, valor pago/devido, diferenças, abatimentos e reflexos permitidos. Documentação amostral de três holerites não comprova automaticamente toda a série. Separar vencimento, mora, correção e eventuais marcos judiciais; não impor termo universal de juros a toda rubrica. Não congelar Selic desdeEC113 como índice permanente. Conferir redações e eficácia temporal de EC113/2021 e EC136/2025, entidade devedora, fase anterior ao requisitório e fase de requisição/pagamento. EC136 art3 alterou o regime dos requisitórios federais, e art2/ADCT97§§16/16-A trata dos estaduais/distritais/municipais com marco próprio: não transpor regra entre entes/fases nem somar índices incompatíveis. Acesso ao texto vigente e jurisprudência temporal essencial precede qualquer índice ou liquidação concreta; faltando isso, entregar planilha estrutural com campos pendentes, não número/índice inventado. Conferir coisa julgada e normas supervenientes pertinentes.
6. PEDIDOS: formular somente parcelas/períodos/reflexos sustentados e não prescritos, indicando lei e prova. Recebimento futuro só se requisitos e continuidade demonstrados. Admitir falta de fundamento, pedidos subsidiários coerentes e prova adicional. Valor da causa conforme CPC292 e pedidos efetivos, sem fórmula automática. Citação, provas e demais requerimentos conforme procedimento realmente cabível.
7. ENTREGA: diagnóstico, cronologia, quadro de prova e fontes oficiais com URL/data/recortes lidos, memória ou pendências de cálculo, argumentos contrários e minuta limitada ao demonstrado. Ação coletiva exige análise própria de legitimidade/representação/autorizações/alcance; não presumir que sindicato e associação são equivalentes ou que sempre reduzem custos. Não inventar jurisprudência, rubrica, protocolo ou simulação. Revisão profissional final; sem garantia de êxito.

## Dicas

• Reúna a série financeira suficiente e documentos de cada requisito da parcela, não apenas três holerites por conveniência.
• Não trate PCMSO como prova universal de insalubridade/periculosidade; confira laudo, regime específico e marcos pertinentes.
• Cobrança comum pode ser cabível mesmo com ato recente; MS tem pressupostos e limites patrimoniais próprios.
• Prescrição exige cronologia e distinção de fundo do direito/trato sucessivo; requerimentos e negativas importam.
• Juros/correção exigem atualização temporal e por ente/fase, inclusive EC136, com verificação técnica antes de liquidar. Reflexos e prestações futuras não são automáticos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100013 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
