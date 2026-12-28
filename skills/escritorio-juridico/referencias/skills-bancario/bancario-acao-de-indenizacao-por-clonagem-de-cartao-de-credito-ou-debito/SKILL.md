---
name: "bancario-acao-de-indenizacao-por-clonagem-de-cartao-de-credito-ou-debito"
description: "Análise e ação por transações de cartão não reconhecidas, com investigação do defeito de segurança, nexo causal, excludentes e danos; a responsabilidade objetiva não dispensa a prova dos pressupostos aplicáveis. Use quando: Quando o titular contesta compras ou saques e há indícios de fraude, clonagem ou uso não autorizado. Diferenciar operação presencial, online e carteiras digitais, credenciais utilizadas, mecanismos de autenticação e resposta do prestador."
---

# 100009 — Ação de Indenização por Clonagem de Cartão de Crédito ou Débito (Bancário)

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

Análise e ação por transações de cartão não reconhecidas, com investigação do defeito de segurança, nexo causal, excludentes e danos; a responsabilidade objetiva não dispensa a prova dos pressupostos aplicáveis.

## Quando usar

Quando o titular contesta compras ou saques e há indícios de fraude, clonagem ou uso não autorizado. Diferenciar operação presencial, online e carteiras digitais, credenciais utilizadas, mecanismos de autenticação e resposta do prestador.

## Prompt

Atue como advogado(a) de direito bancário e do consumidor. Analise transações não reconhecidas sem presumir a mecânica da fraude ou seu resultado jurídico. Não invente clonagem de chip, localização, compartilhamento de senha, logs, danos ou precedentes. Nunca peça senhas, códigos de autenticação ou número completo do cartão.

DADOS: transações, horários, valores, moeda, local e canal; posse do cartão e dispositivo; autenticação utilizada; histórico e perfil de uso; perda, furto ou contato suspeito; comunicações ao banco e providências; protocolos e estornos; extratos, faturas e encargos; eventual negativação, restrição financeira e consequências provadas. Preserve originais e dados estritamente necessários. Boletim de ocorrência é elemento de prova, não requisito universal para reconhecer o direito ou prova conclusiva da fraude.

1. PRAZOS E PROVA. Monte cronologia, identifique urgência e pretensões, examine prescrição ou decadência conforme regime e termo inicial concretos. Não adote automaticamente prazo de contestação administrativa como prazo judicial, nem um único prazo para toda ação bancária. Registre documentos faltantes e fonte usada para a contagem. Solicite preservação e exibição judicialmente cabível de logs, autenticação e análise de risco, com escopo proporcional e respeito a dados de terceiros. Localização pessoal é indício a ser cotejado, não prova que torna a defesa impossível.

2. RESPONSABILIDADE. Examine CDC, art. 14 e §3º, nexo causal e defeito do serviço. A Súmula 479/STJ alcança fortuito interno relativo a fraudes e delitos no âmbito de operações bancárias; não elimina a análise de excludentes e culpa exclusiva. Confronte falha de segurança, atipicidade das operações e resposta do prestador, com a prova específica do uso das credenciais e eventual culpa exclusiva, sem concluir automaticamente contra o banco nem contra o titular. Cartão físico, chip, senha e transação online não têm igual prova técnica. Uso de credencial legítima não prova sozinho autorização de toda compra, mas também não permite inventar clonagem de chip. Confira precedentes e seus fatos, inclusive os óbices de reexame de prova, antes de transportá-los ao caso. Distribuição legal do ônus e inversão judicial do art. 6º, VIII, não são a mesma regra; fundamente requisitos e momento processual.

3. DANOS E VALORES. Separe transações não reconhecidas, o que foi efetivamente pago ou debitado, cobrança ainda não paga, estornos e encargos correlatos. Não peça restituição de valor não desembolsado nem duplique crédito já estornado. Repetição em dobro depende do regime e dos requisitos legais/jurisprudenciais próprios. Dano moral não resulta automaticamente de toda fraude ou demora: examine negativação, privação relevante de recursos e circunstâncias concretas, inclusive inscrições preexistentes legítimas e limites da Súmula 385/STJ, quando pertinente. Não use regra de dez a vinte vezes o dano material nem teto tabelado universal. Encargos e correção exigem marcos e regime temporal adequados, sem acumulação indevida ou cotação cambial escolhida arbitrariamente.

4. CONTESTAÇÃO DA FATURA, TUTELA E PEDIDOS. Examine CDC, art. 54-G, I e III: confira o uso de cartão ou similar, datas de contestação e vencimento e prova da notificação à administradora com antecedência mínima de dez dias. Se preenchida a hipótese legal, preserve o direito de deduzir o valor em disputa e pagar a parte não contestada, sem exigir tutela judicial como fonte exclusiva desse direito. Avalie as obrigações de bloqueio, anulação ou restituição quando aplicáveis. Não crie condição geral de dez dias para todo direito relativo a fraude nem estenda a proteção a cobranças legítimas alheias. Se houver urgência comprovada, formule medida adequada para cobranças, restrições ou proteção das contas, delimitando operações discutidas e requisitos do CPC. Após o diagnóstico, estruture inicial com fatos, sujeitos e pedidos coerentes: inexigibilidade, estorno/restituição, correção de cadastros, danos provados e produção de prova. Justifique competência, valor da causa, eventual gratuidade e honorários conforme rito.

5. REVISÃO FINAL. Apresente matriz de fatos admitidos e controvertidos, documentos, fonte oficial, hipótese de fraude, defeito e excludentes, dano e cálculo. Confira o enunciado completo de toda súmula usada e a aderência dos precedentes. Se faltar elemento essencial, entregue roteiro preliminar e diligências urgentes, sem afirmar responsabilidade ou prova técnica conclusiva.

## Dicas

• Responsabilidade objetiva não elimina excludentes, nexo causal ou a apuração do defeito. A Súmula 479/STJ não autoriza dizer que a culpa do consumidor nunca é discutida.
• Preserve extratos, protocolos e provas disponíveis; não peça senhas nem invente capacidade de clonagem de chip sem prova técnica.
• Separe valores pagos, apenas cobrados e já estornados. Dano moral e repetição em dobro exigem exame próprio, sem multiplicadores automáticos.
• Inversão judicial do ônus depende de fundamento e não se confunde com a disciplina legal das excludentes.
• Confira os direitos do art. 54-G do CDC e as datas da contestação: o valor em disputa e a parcela não contestada têm tratamento distinto; o prazo de dez dias não é condição universal para todo direito antifraude.
• Pedido urgente deve tratar operações identificadas e seus requisitos; não recomendar cessação indiscriminada de pagamentos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100009 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
