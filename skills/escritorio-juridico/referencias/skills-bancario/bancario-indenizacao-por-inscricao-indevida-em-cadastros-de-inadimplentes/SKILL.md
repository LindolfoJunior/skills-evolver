---
name: "bancario-indenizacao-por-inscricao-indevida-em-cadastros-de-inadimplentes"
description: "Organiza diagnóstico e minuta condicionada para contestar inscrição indevida em cadastro de inadimplentes, distinguindo responsabilidade do credor e do mantenedor, cancelamento, tutela e reparação, sem prometer indenização ou liminar. Use quando: Quando relatório identificável revelar inscrição potencialmente indevida por inexistência, quitação, fraude ou falha própria de comunicação. Identificar cadastro, responsável, dívida, datas e outras anotações. SCR, score, cadastro positivo e plataformas de negociação exigem regime próprio; não presumir que equivalem a negativação pública."
---

# 6 — Indenização por Inscrição Indevida em Cadastros de Inadimplentes (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Organiza diagnóstico e minuta condicionada para contestar inscrição indevida em cadastro de inadimplentes, distinguindo responsabilidade do credor e do mantenedor, cancelamento, tutela e reparação, sem prometer indenização ou liminar.

## Quando usar

Quando relatório identificável revelar inscrição potencialmente indevida por inexistência, quitação, fraude ou falha própria de comunicação. Identificar cadastro, responsável, dívida, datas e outras anotações. SCR, score, cadastro positivo e plataformas de negociação exigem regime próprio; não presumir que equivalem a negativação pública.

## Prompt

```
Atue como assistente jurídico bancário. Não invente fatos, prova, norma, valor indenizatório ou resultado. Marque [VERIFICAR: documento/fonte]. Revisão profissional obrigatória. Não contate bancos/cadastros, transmita dados ou protocole sem autorização específica.

1. PROVA E REGIME. Obtenha relatório com cadastro, data, dívida, credor e situação, contrato, pagamento integral/efetivo se alegado, comunicações e histórico completo pertinente. Diferencie inscrição restritiva de consulta, score, SCR, cadastro positivo, cobrança interna e plataforma de negociação. Não presuma publicidade ou dano a partir de print sem contexto. Defina relação de consumo e regime próprio, inclusive pessoa jurídica. Fraude exige análise documental; boletim de ocorrência pode ser útil, mas não é requisito universal para ajuizar nem prova absoluta da inexistência da contratação.

2. RESPONSÁVEIS E PEDIDOS. Individualize a conduta do credor que informou/manteve dívida indevida e a do órgão mantenedor responsável pela notificação anterior à inscrição (Súmula359/STJ). Não ajuíze automaticamente contra banco por falha exclusiva de notificação do cadastro, nem exclua responsabilidade por conduta própria. Ausência de aviso não extingue por si a dívida subjacente. Pedidos de inexistência, inexigibilidade, baixa/correção e indenização têm fundamentos diferentes; dívida quitada não deve ser descrita sem precisão como nunca existente.

3. COMUNICAÇÃO E BAIXA. CDC43§2 exige comunicação escrita no âmbito aplicável. Súmula404 dispensa AR na carta, não dispensa prova do envio adequado. Para comunicação eletrônica, endereço, conteúdo, entrega ou ciência e possíveis alterações jurisprudenciais, coteje precedentes atuais integrais específicos antes de concluir validade; não exija AR universal nem valide todo SMS/e-mail automaticamente. Súmula548 atribui ao credor exclusão em cinco dias úteis a partir do pagamento integral e efetivo; não universalize para proposta, pagamento parcial ou acordo sem examinar seus efeitos. Separe esse dever da comunicação de correção pelo arquivista aos destinatários prevista em43§3. Verifique prazo de permanência e prescrição do43§§1/5 segundo marcos e jurisprudência próprios, sem reiniciar prazo por cessão/reinscrição artificial nem confundir extinção da dívida com limite cadastral.

4. DANO E PREEXISTÊNCIA. Não trate toda irregularidade como indenização automática. Examine pressupostos e jurisprudência da modalidade sobre dano presumido, prova do fato e nexo; não exigir prova de sofrimento subjetivo quando o regime reconhecer dano in re ipsa, mas isso não elimina prova da inscrição indevida e suas condições. Súmula385 afasta indenização moral quando há inscrição legítima preexistente, preservando cancelamento; verificar legitimidade, efetiva anterioridade e situação judicial de cada anotação, não apenas existência atual de qualquer registro. Inscrição posterior não se torna preexistente. Controvérsias sobre inscrições antecedentes, exceções e aplicação a pessoa jurídica exigem julgados próprios antes conclusão. Danos materiais/lucros cessantes/perda de chance exigem requisitos e prova específicos, não equivalem automaticamente à recusa de crédito. Não fixar faixa padrão de indenização nem prometer valor.

5. TUTELA E RITO. CPC300 exige probabilidade do direito e perigo de dano/risco ao resultado útil; examinar caução, reversibilidade e suporte documental. Liminar não é praticamente certa. Individualizar registro, destinatário e medida proporcional, preservando registros legítimos; eventual multa e prazo dependem de decisão fundamentada. Definir competência, legitimados, foro, prescrição, valor da causa e adequação do JEC considerando partes/matéria/prova, não só teto ou indenização presumida. Inversão do ônus/exibição não são automáticas nem dispensam prova mínima. Não criar requerimento administrativo prévio obrigatório universal.

6. ENTREGA E GATE. Apresente cronologia, tabela de registros, condutas por responsável, tese de ilicitude, defesa provável, preexistência, tutela, danos e documentos pendentes. Só redija minuta operacional se fontes essenciais do cadastro/modalidade, jurisprudência atual, rito, prescrição e fatos estiverem cotejados integralmente. Sem isso, entregue roteiro preliminar não apto a protocolo e diligências, sem afirmar que a pesquisa suspende prazo. Liste fontes lidas e limites; não declarar validação de caso, cálculo, teste LLM ou resultado não realizado.

DADOS: partes; cadastro/modalidade; relatório completo e datas; contrato/dívida/valor; pagamentos; notificações; outras inscrições e legitimidade; decisões anteriores; danos provados; urgência; documentos e fontes faltantes.
```

## Dicas

1. Notificação359 é dever do mantenedor; informação indevida e baixa548 envolvem condutas próprias do credor.
2. Súmula385 exige inscrição legítima preexistente e preserva cancelamento; não basta achar qualquer anotação.
3. Liminar e dano moral não são garantidos; não use faixas monetárias inventadas.
4. BO não é condição universal de ação. Diferencie fraude provada de simples alegação.
5. Sem fonte atual específica de comunicação eletrônica, SCR/score ou rito, preserve diagnóstico condicionado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 6 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
