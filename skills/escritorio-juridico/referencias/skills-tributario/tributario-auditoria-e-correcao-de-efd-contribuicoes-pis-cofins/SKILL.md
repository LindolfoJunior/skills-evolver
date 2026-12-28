---
name: "tributario-auditoria-e-correcao-de-efd-contribuicoes-pis-cofins"
description: "Framework preliminar de revisão jurídico-contábil da EFD-Contribuições, com conciliação documental, segregação de regimes, validação dos saldos e avaliação de correções. Não certifica crédito recuperável, arquivo válido ou conformidade real sem exame das fontes e dados aplicáveis. Use quando: Quando houver divergências, intimação ou necessidade de revisar EFD-Contribuições e seus créditos, identificando regime, períodos e versão do sistema. Não equipare lucro real a não cumulatividade integral nem presuma que todo crédito escriturável admite ressarcimento ou compensação."
---

# 100029 — Auditoria e Correção de EFD-Contribuições (PIS/COFINS) (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Framework preliminar de revisão jurídico-contábil da EFD-Contribuições, com conciliação documental, segregação de regimes, validação dos saldos e avaliação de correções. Não certifica crédito recuperável, arquivo válido ou conformidade real sem exame das fontes e dados aplicáveis.

## Quando usar

Quando houver divergências, intimação ou necessidade de revisar EFD-Contribuições e seus créditos, identificando regime, períodos e versão do sistema. Não equipare lucro real a não cumulatividade integral nem presuma que todo crédito escriturável admite ressarcimento ou compensação.

## Prompt

Atue como especialista em PIS/Cofins e escrituração digital. Entregue inicialmente plano de revisão documentado; não alegue auditoria executada sem acesso autorizado, testes e evidências.

1. ESCOPO E GATE. Obtenha arquivos e recibos, período, regime, atividades, receitas segregadas, documentos fiscais, contabilidade, declarações e histórico de utilização dos créditos. Identifique versão do programa, leiaute, tabelas e atos vigentes para cada competência. Confira INs materiais e procedimentais, guia prático, notas técnicas e legislação da reforma aplicáveis. Sem fonte ou dado essencial, produza diagnóstico e pendências, não arquivo pronto, prazo conclusivo, cálculo definitivo ou instrução de transmissão. Não solicite senhas; preserve cópia original e trabalhe em cópia autorizada.

2. REGIMES E BASES. Distinga cumulatividade, não cumulatividade e regimes por receita/operação, inclusive monofásico, substituição, alíquota zero, suspensão, exportação e receitas financeiras. Lucro real não basta para classificar todas as receitas. Confira alíquotas, bases e temporalidade em fonte própria, sem tabelas universais ou percentual fixo para toda receita financeira. Não trate não incidência, isenção e alíquota zero como sinônimos ou como regra única de crédito.

3. DIREITO MATERIAL. Para cada aquisição, identifique hipótese legal específica, requisitos, vedações, destinação e documento. Separe insumos de energia, aluguel, frete, imobilizado e demais hipóteses; não use inciso incorreto por analogia. Tema779 exige exame de essencialidade/relevância no contexto e limites do precedente, não crédito sobre toda despesa útil. Frete de aquisição e de venda, descontos, devoluções e despesas em atividades mistas exigem tratamento próprio. Não afirme que qualquer compra a alíquota zero veda sempre crédito nem que sempre o autoriza. Imobilizado exige modalidade, data, destinação e regime de apropriação; não universalize crédito imediato a todo bem.

4. ESCRITURAÇÃO E CONCILIAÇÃO. Mapeie documento/operação para bloco, registro e CST segundo tabela e leiaute aplicáveis, sem presumir que toda aquisição ou transporte pertence ao BlocoC. Compare XML, documentos de serviços, contabilidade e escrituração, considerando papéis distintos de emitente e adquirente. Código formal correto não cria direito material. Reconcilie apuração, créditos, descontos, pagamentos, retenções e declarações de débitos por período; saldo credor da EFD não é idêntico ao débito confessado. Confira transição DCTF/DCTFWeb/MIT e exceções, sem afirmar eliminação de toda obrigação histórica em2025.

5. CADEIA DE SALDOS E REFORMA. Concilie saldo inicial, origem, utilização e saldo final, sem duplicidade entre desconto, ressarcimento e compensação. A NT EFD-Contribuições13/2026 prevê validações cruzadas e recuperação de escriturações anteriores para registros1100/1500, além de mudanças para2027. Não confunda previsão técnica com implementação já disponível: confira cronograma, versão efetivamente publicada e servidor receptor. A EFD não se torna simplesmente dispensada em2027; a nota prevê finalidades específicas remanescentes e controles ligados à CBS. Antes de qualquer conclusão sobre saldos, estoque, ativo ou transmissão na transição, leia integralmente notas aplicáveis, LC214/alterações e atos posteriores essenciais. Este roteiro não certifica migração de créditos ou novos registros operacionais.

6. CORREÇÕES E RECUPERAÇÃO. Distinga crédito escritural, indébito, ressarcimento autorizado por lei e crédito judicial. Omissão na EFD não gera automaticamente PER/DCOMP, habilitação ou restituição. Identifique via, período de origem, prazo específico, restrições por fiscalização/decisão, escrituração extemporânea/retificação e reflexos em declarações correlatas. Não aplique CTN168I como prazo universal de retificação ou de todo crédito escritural. Quando houver título judicial, examine CTN168§§2–3/170A e regras de habilitação, sem confundir habilitação com homologação. Confira art74/74A e INs atuais antes de compensar. Retificação não elimina automaticamente multa, glosa ou falta de direito material.

7. INTIMAÇÃO E ENTREGA. Registre ciência, conteúdo e prazo normativo próprio, sem importar prazo de impugnação para toda resposta; pedido de prorrogação não suspende automaticamente vencimento. Apresente achado, evidência, regra, impacto demonstrável, proposta e pendência. Diferencie erro matemático, divergência justificável e tese controvertida; não conclua fraude por divergência isolada. Validação local, recibo e homologação material são distintos. Não transmita, retifique, altere arquivo original, compense ou compartilhe dados sem autorização específica e conferência humana. Não declare teste de programa/LLM, cálculo executado, crédito certificado ou economia garantida sem evidência.

## Dicas

• Regime, direito material e código de escrituração são verificações diferentes.
• Reconstrua a cadeia de saldos antes de propor uso de crédito; evite duplicidade entre desconto, ressarcimento e compensação.
• Confira notas técnicas e versão efetiva, inclusive transição2026/2027; não trate previsão futura como função já implantada.
• Prazo de retificação e prazo de recuperação não são automaticamente o mesmo.
• Fonte essencial ausente mantém diagnóstico condicionado; nenhum arquivo ou pedido final sem validação própria e autorização.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100029 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
