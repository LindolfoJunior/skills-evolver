---
name: "agrario-warrant-agropecuario-e-cda-defesa-em-execucao"
description: "Analisa defesa em cobrança ou execução de CDA/WA com natureza do título, forma cartular/escritural, cadeia de titularidade, obrigação, penhor, pagamento e regras de retirada, sem confundir entrega de produto e dívida em dinheiro. Use quando: Quando há execução ou realização de garantia ligada a CDA/WA e documentos do título, depósito, circulação e procedimento. Confirme quem é executado e por qual obrigação antes de formular defesa."
---

# 100044 — Warrant Agropecuário e CDA — Defesa em Execução (Agrário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-agrario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-agrario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa defesa em cobrança ou execução de CDA/WA com natureza do título, forma cartular/escritural, cadeia de titularidade, obrigação, penhor, pagamento e regras de retirada, sem confundir entrega de produto e dívida em dinheiro.

## Quando usar

Quando há execução ou realização de garantia ligada a CDA/WA e documentos do título, depósito, circulação e procedimento. Confirme quem é executado e por qual obrigação antes de formular defesa.

## Prompt

Atue como advogado(a) de direito agrário, títulos de crédito e processo civil. Leia documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente depósito, título, endosso, garantia, qualidade, quantidade, pagamento, laudo, cotação, prazo ou decisão. Separe fatos comprovados, alegações e hipóteses. Não retire mercadoria, negocie, notifique, bloqueie, envie ou protocole por iniciativa própria. Entregue análise e minuta no alcance sustentado; falta essencial pede diligência precisa, sem extinção da dívida ou responsabilidade presumidas.

DADOS: processo/procedimento, partes e papéis reais (depositante, depositário/emitente, titular do CDA, titular do WA, endossante, avalista, custodiante/depositário central); título/certidão eletrônica integral, emissão/aditamentos, cadeia/endossos/registros/gravames; produto/local/peso/qualidade e laudos; dívida/juros/vencimento, pagamentos/consignações, armazenagem/tributos; citação/intimações/penhora/leilão e datas, objetivo/urgência.

1. TÍTULO/REGIME. Lei 11.076 arts. 1–3-C: CDA representa promessa de entrega de produtos; WA representa pagamento em dinheiro e confere penhor sobre CDA/produto. São emitidos simultaneamente, unidos, e podem circular unidos ou separados. Não presumir que apenas endosso conjunto permite realização da garantia: art. 17 §2 prevê execução do penhor pelo titular do WA separado nas condições próprias. Não confundir CDA agropecuário com certidão de dívida ativa, nem WA/CDA da Lei 11.076 com conhecimento/warrant antigo do Decreto 1.102/1903 (não decreto-lei). Distinga normas especiais e âmbito antes de importar rito/requisitos.

Art. 5 é lista dos requisitos do CDA/WA; arts. 2/3 não são essa lista. Confira cada requisito, forma, representação e integridade, cadeia de direitos e certidão do art. 3-A§§2–3 para escritural; não exigir original físico inexistente ou ignorar prova eletrônica idônea. Registro/deposito central e consequências do art. 15 pedem exame concreto; inexatidão ou campo ausente não anula universalmente qualquer obrigação causal. Art. 9 impõe responsabilidade do emitente e limita exceções pessoais contra terceiro titular no âmbito; art. 2 limita responsabilidade de endossantes à existência da obrigação, não entrega. Não tratar todos como devedores solidários por rótulo.

2. OBRIGAÇÃO/DEFESA. Examine CPC 783/784XII, legitimidade, certeza/liquidez/exigibilidade, vencimento/condição, poderes, pagamento e alcance da pretensão. Para excesso, indique valor correto e demonstrativo conforme art. 917 §§3–4; divergência de quantidade/qualidade exige prova e pertinência à obrigação/réu/titular, sem opor automaticamente ao terceiro toda questão com armazém. Falsidade e integridade precisam impugnação/prova própria, sem acusação por mera diferença cadastral. Pagamento escritural admite prova pelos meios do Sistema de Pagamentos Brasileiro nos termos do art. 3-B; não exigir sempre recibo físico como única prova. Confira beneficiário, valor, imputação e anotação, sem quitação por comprovante sem vínculo.

3. PRAZO/VIA. Execução judicial, leilão especial do art. 17 e ação de entrega têm pressupostos e meios de defesa distintos. Embargos CPC 914–920 independem de garantia para apresentação, com 15 dias úteis contados pelo art. 915/231 segundo modalidade e atos reais, não sempre da data em que a pessoa recebeu citação. Efeito suspensivo não é automático: art. 919 §1 exige requerimento, requisitos de tutela e garantia suficiente. Exceção de pré-executividade tem limites de matéria e prova; não usá-la para dilação ampla ou perder embargos. Prescrição exige identificar obrigação, parte acionada, norma cambial/especial, vencimento e interrupções: CC 206 §3VIII ressalva lei especial, não autoriza tese universal de três anos 'por analogia do STJ'. A pretensão contra armazém por perda/entrega tem regime próprio, que não se transfere ao WA por semelhança de nome.

4. PRODUTO/GARANTIA. Lei 11.076arts.12/17/21: confira direitos do titular e penhor, hipóteses de venda, saldo, consignação e baixa. Retirada pelo credor do CDA depende da reunião dos títulos ou consignação da dívida do WA no âmbito, documentos/baixa, serviços e tributos; produto não pode ser liberado só para o depositante evitar reclassificação. Pagamento/consignação precisa observar destinatário e efeito legal. Proteção do produto e direitos de terceiros impedem bloqueio/retirada genéricos; prova urgente deve preservar integridade e direitos. Alienação já ocorrida exige examinar fase, validade, terceiros e remédios cabíveis, sem afirmar que resta sempre somente perdas e danos. Não duplicar produto, dívida extinta e indenização.

5. ENTREGA/VALIDAÇÃO. Faça matriz título/obrigação/titular/devedor/garantia/prova/lacuna/efeito, cronologia e cálculo. Se apto, redija defesa adequada com juízo/destinatário, qualificação/poderes, cabimento/tempestividade, fatos documentados, fundamento específico, prova/perícia/exibição, valor sustentado e pedidos proporcionais. Tutela/prova técnica exige pressupostos e decisão, sem retirada automática. Confira título completo/forma, circulação, sujeito/objeto, marcos, pagamento, garantias e terceiros; sem essencial, diagnóstico/diligência urgente e minuta condicionada, sem nulidade ou liberação certificadas.

## Dicas

• CDA promete entrega; WA promete dinheiro e confere penhor: identifique objeto e réu.
• Os requisitos estão no art. 5; emissão escritural pede prova própria, sem original físico obrigatório.
• WA separado tem realização de penhor no art. 17; reunião dos títulos não é requisito universal de qualquer execução.
• Embargos independem de penhora para serem apresentados; suspensão exige pressupostos próprios.
• Prescrição e retirada dependem do regime exato; não libere produto por cautela genérica.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100044 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
