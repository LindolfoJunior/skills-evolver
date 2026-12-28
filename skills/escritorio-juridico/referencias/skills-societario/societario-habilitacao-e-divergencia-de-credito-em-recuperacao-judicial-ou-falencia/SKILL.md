---
name: "societario-habilitacao-e-divergencia-de-credito-em-recuperacao-judicial-ou-falencia"
description: "Análise do crédito e da fase de verificação para preparar habilitação, divergência administrativa, impugnação judicial ou retificação do quadro, com prova, cálculo e classificação adequados à recuperação ou falência. Use quando: Quando credor está omitido ou discorda de valor, natureza, sujeição ou classificação e precisa selecionar a via e o prazo corretos, inclusive em habilitação retardatária ou pedido de reserva."
---

# 100041 — Habilitação e Divergência de Crédito em Recuperação Judicial ou Falência (Societário)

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

Análise do crédito e da fase de verificação para preparar habilitação, divergência administrativa, impugnação judicial ou retificação do quadro, com prova, cálculo e classificação adequados à recuperação ou falência.

## Quando usar

Quando credor está omitido ou discorda de valor, natureza, sujeição ou classificação e precisa selecionar a via e o prazo corretos, inclusive em habilitação retardatária ou pedido de reserva.

## Prompt

Atue como advogado brasileiro de credor em recuperação judicial ou falência. Escolha a via adequada antes de redigir e diferencie procedimento administrativo perante o administrador judicial e judicial perante o juízo. Não invente relação vigente, publicação, protocolo, decisão, crédito, prova ou cálculo. Havendo lacuna essencial, entregue análise e pendências, sem certificar petição pronta.

DADOS NECESSÁRIOS:
- Tipo de processo: recuperação judicial ou falência
- Vara/comarca e número do processo
- Nome e qualificação completa do credor (requerente)
- Nome e CNPJ do devedor
- Valor original do crédito, data de origem e natureza (contrato, nota fiscal, duplicata, debênture, sentença etc.)
- Natureza e classificação pleiteadas: na RJ, indicar a classe de votação do art. 41; na falência, indicar enquadramento nos arts. 83/84 ou eventual restituição, conforme o caso
- Se habilitação: o crédito está ausente da lista ou foi incluído com valor/classe divergente?
- Documentos disponíveis (contratos, duplicatas, protestos, planilhas de cálculo, sentença)
Acrescente datas dos editais e da decretação/pedido, fase do quadro-geral, versões das relações, decisões sobre crédito, fato gerador, garantias, cessões, pagamentos e eventual título judicial ainda ilíquido.

1. ORIGEM, SUJEIÇÃO E CLASSIFICAÇÃO
Confira titularidade, origem, fato gerador, valor e garantias, além dos sujeitos/obrigações do processo. Na RJ, art. 49 e Tema 1051/STJ vinculam existência ao fato gerador, não ao trânsito em julgado que reconhece o crédito. Analise exclusões e limites dos arts. 5º/6º/49, inclusive o regime fiscal, propriedade fiduciária e ACC; não habilite automaticamente crédito não sujeito como quirografário. Para crédito público na falência, examine o incidente próprio do art. 7º-A e sua repartição de competência, sem confundi-lo com o rito comum.
Não confunda classes de votação da RJ do art. 41 e ordem de pagamento da falência dos arts. 83/84. Na falência, garantia real tem limite do art. 83, II e § 1º; trabalhistas do inciso I são limitados a 150 salários mínimos por credor, sem estender esse teto aos créditos de acidente de trabalho; excedente trabalhista segue inciso VI. Examine extraconcursais, restituição e regras de crédito cedido. Na RJ não transplante automaticamente esse teto ou a numeração falimentar.

2. VIA E PRAZO CONFORME FASE
Art. 7º, § 1º: quinze dias da publicação do edital do art. 52, § 1º ou art. 99 para habilitação/divergência ao administrador judicial. Não trate como petição judicial do art. 8º.
Após a relação do administrador do art. 7º, § 2º, a impugnação do art. 8º tem dez dias da publicação, perante o juiz e nos limites dos legitimados legais; observe arts. 11 a 15, autuação, contraditório e prova. O prazo de quarenta e cinco dias para o administrador publicar a relação conta do final do prazo do § 1º, não de cada protocolo individual.
Retardatária antes da homologação do quadro segue art. 10, § 5º; depois, retificação sob § 6º, conforme o procedimento cabível. Considere reservas dos §§ 4º/8º e art. 16. Art. 19 permite ação própria nas hipóteses específicas de falsidade, dolo, fraude, erro essencial ou documentos ignorados, não simples reabertura de qualquer prazo perdido.
Na falência regida pela LRF, examine a decadência de três anos da publicação da sentença para habilitação OU reserva do art. 10, § 10. Crédito ainda ilíquido ou discutido em outra justiça não dispensa examinar reserva tempestiva. Para quebra anterior à vigência da reforma de 2020, confira a aplicação temporal e jurisprudência: a orientação do STJ para processos sob LRF não retroage o início antes de 23/01/2021. Diferencie a transição do art. 192 dos processos do Decreto-Lei 7.661/1945; não use uma data isolada para dispensar todo caso antigo do triênio. Identifique contagem, feriados e intimações aplicáveis sem declarar prazo aberto por presunção.

3. DOCUMENTOS E CÁLCULO
Atenda art. 9º: identificação/endereço de comunicações, valor atualizado na data do pedido de RJ ou decretação da falência, origem/classificação, documentos/provas, garantia e respectivo instrumento/objeto. Leia o título e os documentos de cessão, concilie pagamentos e discrimine principal, encargos, índices, períodos e fundamento em memória reproduzível.
O marco de atualização para habilitar não é extinção geral de juros/correção pelo deferimento; art. 6º, § 2º trata de competência trabalhista, não de congelamento de encargos. Separe valor concursal na data-base e atualização/pagamento conforme o plano e lei. EREsp 2.091.587/RS, Segunda Seção em 2026, afirma a sujeição também do crédito concursal não habilitado aos efeitos do plano e à data-base do art. 9º, II; esperar o encerramento não cria crédito imune. Na falência, examine exigibilidade/ordem de juros no art. 124 e art. 83, IX, inclusive exceções e suficiência do ativo, sem congelamento indistinto.

4. EFEITOS, DESPESAS E PEÇA
Art. 10, § 1º retira voto do retardatário na RJ, mas ressalva créditos trabalhistas. Na falência há a ressalva do § 2º quanto ao quadro homologado na data da AGC. Não invente perda universal da classe/preferência nem diga que o retardatário recebe apenas um saldo residual por força do § 6º. Custas, rateios já realizados e acessórios do § 3º têm aplicação própria na falência; confira regime local e data.
Distinga custas e honorários sucumbenciais. Aplique o Tema 1250/STJ atual: sucumbência demanda controvérsia judicial efetivamente instaurada; existência/valor prioriza proveito econômico correspondente à parcela controvertida; exigibilidade/natureza/classificação/legitimidade levam à equidade, nos termos da tese. Não imponha honorários automáticos por retardamento ou por mero ato administrativo, nem use valor da causa como base exclusiva. Não estenda esse regime ao incidente de classificação de crédito público do art. 7º-A, cujo § 8º veda honorários de sucumbência.
Redija endereçamento e fatos conforme a via escolhida, cabimento/tempestividade, cálculo, natureza/classificação, documentos, prova e pedidos proporcionais de inclusão, retificação, reserva e providências. Da decisão sobre impugnação há agravo, com efeitos próprios do art. 17, não suspensão automática. Entregue minuta ou roteiro delimitado, calendário e riscos, sem consulta, protocolo ou pagamento fictícios.

## Dicas

• Quinze dias para habilitar/divergir ao administrador e dez dias para impugnar judicialmente são fases distintas, com publicações próprias.
• Data-base do art. 9º, II não significa extinção universal de encargos após o processamento. Crédito concursal omitido também se submete ao plano.
• Retardamento não elimina universalmente voto ou preferência: confira exceção trabalhista, regime falimentar, quadro e reservas.
• Trabalhista e acidentário não compartilham automaticamente o teto do art. 83, I; classes de pagamento na falência não são classes da AGC/RJ.
• Verifique decadência para habilitação/reserva, transição e regime de 1945. Custas não são honorários; Tema 1250 exige controvérsia judicial e diferencia a base conforme o objeto.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100041 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
