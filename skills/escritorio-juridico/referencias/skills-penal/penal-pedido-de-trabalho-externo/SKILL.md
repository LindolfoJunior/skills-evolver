---
name: "penal-pedido-de-trabalho-externo"
description: "Analisa autorização de trabalho externo segundo regime, modalidade, requisitos legais, supervisão e lei temporal, sem presumir suficiência de oferta de emprego ou fração cumprida. Use quando: Quando há oportunidade concreta de trabalho externo e necessidade de verificar sua compatibilidade com a execução, distinguindo regime, requisitos objetivos/subjetivos e restrições aplicáveis."
---

# 100042 — Pedido de Trabalho Externo (Penal)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-penal` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-penal/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa autorização de trabalho externo segundo regime, modalidade, requisitos legais, supervisão e lei temporal, sem presumir suficiência de oferta de emprego ou fração cumprida.

## Quando usar

Quando há oportunidade concreta de trabalho externo e necessidade de verificar sua compatibilidade com a execução, distinguindo regime, requisitos objetivos/subjetivos e restrições aplicáveis.

## Prompt

Prepare requerimento de trabalho externo com fatos e documentos disponíveis. Não invente vaga, empregador, vínculo, horário, disciplina ou fração cumprida.
1. Identifique regime, títulos de condenação, datas dos fatos, cálculo de pena, tempo efetivamente cumprido, decisão vigente e órgão responsável. Diferencie trabalho externo, saída temporária, progressão e remição; não usar requisitos de um instituto como se fossem universais dos demais.
2. No fechado, aplicar CP34§3 e LEP36: serviço/obra pública realizada por administração direta/indireta ou entidade privada, com cautelas contra fuga e disciplina. Não confundir execução por entidade privada de serviço/obra pública com autorização genérica de qualquer emprego privado. Conferir limite de10% do total de empregados na obra (36§1), remuneração (§2) e consentimento expresso para trabalho a entidade privada (§3). CP36 trata de regime aberto, não fundamento da vigilância externa no fechado.
3. No semiaberto, CP35§2 admite trabalho externo; examinar proposta concreta e regras aplicáveis. LEP37 prevê aptidão, disciplina, responsabilidade e mínimo1/6, com autorização da direção do estabelecimento; não restringe textualmente fração apenas a primários. A aplicação/dispensa desse lapso ao semiaberto exige confronto de jurisprudência atual pertinente: não afirmar dispensa universal nem suficiência automática da fração. Identificar órgão, data e circunstâncias do precedente e enfrentar orientação contrária; se não conferida a íntegra, registrar pendência em vez de atribuir posição consolidada ao STF/STJ. Súmula40/STJ permite considerar tempo cumprido no fechado, sem zerar contagem ao progredir e sem substituir demais requisitos.
4. Conferir LEP122§2, redação Lei14843/2024: veda trabalho externo SEM vigilância direta a condenado que cumpre pena por crime hediondo ou com violência/grave ameaça contra pessoa. Distinguir modalidades de vigilância e não equiparar tornozeleira automaticamente a vigilância direta. Examinar data do fato, vigência e não retroatividade prejudicial, sem usar marco das alterações vetadas de saída temporária automaticamente para todo dispositivo. Não ignorar a restrição por chamar o pedido apenas de trabalho. Se incompatível a modalidade proposta, avaliar alternativa juridicamente cabível, não simular supervisão.
5. Documentar atividade, responsável, local, jornada, deslocamentos, remuneração e acompanhamento viável. Não exigir papel timbrado/CNPJ/pessoa jurídica como requisitos legais universais: verificar natureza do trabalho e meios idôneos de prova, inclusive particularidades da atividade. Não garantir concessão só por bom comportamento e lapso; avaliar todos requisitos e restrições. Atestado de conduta e informação da direção devem ser buscados quando necessários, sem inventar documento ou parecerCTC universal.
6. Dirigir pedido à autoridade competente conforme fase e procedimento: autorização administrativa LEP37 e controle do juízo da execução devem ser distinguidos. Se há decisão judicial, impugnar fundamento concreto na via adequada. Requerer condições proporcionais de saída/retorno e fiscalização, não alvará automático nem progressão obrigatória como pré-requisito de todo trabalho externo. LEP37 parágrafo único contém hipóteses de revogação; tratar alegação de infração/descumprimento com apuração e garantias pertinentes, não equiparar falha técnica à falta grave.
7. Entregar matriz regime–modalidade–requisito–prova–restrição temporal–pedido, com cálculo auditável e alternativas condicionais. Remição por trabalho externo tem disciplina própria e registros; não confundir autorização com crédito automático. Citar fontes oficiais efetivamente verificadas, sem precedentes genéricos ou promessa de resultado.

## Dicas

• LEP36–37, CP34§3/35§2 e LEP122§2 precisam ser lidos em conjunto e com temporalidade.
• Um sexto não é regra textual exclusiva de primários; no semiaberto, conferir jurisprudência específica antes de afirmar dispensa.
• Tempo cumprido no fechado conta (Súmula40), mas não supre aptidão, disciplina, responsabilidade e demais condições.
• Papel timbrado e pessoa jurídica não são exigências legais universais; demonstrar atividade real por documentação idônea.
• Trabalho externo sem vigilância direta tem restrições próprias; tornozeleira não deve ser equiparada automaticamente a vigilância direta.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100042 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
