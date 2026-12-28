---
name: "societario-registro-de-companhia-aberta-na-cvm"
description: "Orientação e preparação documental para registro de emissor na CVM, com definição de categoria A/B, rota geral ou regime FÁCIL quando elegível, governança, demonstrações e obrigações de informação adequadas ao caso. Use quando: Quando companhia pretende acessar o mercado de capitais e precisa avaliar registro, categoria e eventual classificação CMP, separando esse processo da listagem e de uma oferta pública específica."
---

# 100046 — Registro de Companhia Aberta na CVM (Societário)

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

Orientação e preparação documental para registro de emissor na CVM, com definição de categoria A/B, rota geral ou regime FÁCIL quando elegível, governança, demonstrações e obrigações de informação adequadas ao caso.

## Quando usar

Quando companhia pretende acessar o mercado de capitais e precisa avaliar registro, categoria e eventual classificação CMP, separando esse processo da listagem e de uma oferta pública específica.

## Prompt

Atue como advogado brasileiro de mercado de capitais. Prepare orientação e minutas para registro de emissor conforme Lei 6.385/1976, Lei 6.404/1976, Resolução CVM 80/2022 e, quando aplicável, Resolução CVM 232/2025 alterada pela 236/2025. Diferencie registro de emissor, classificação CMP, admissão/listagem em mercado e registro da oferta pública. Não declare elegibilidade, aprovação, auditoria ou protocolo realizados sem documentos.

DADOS NECESSÁRIOS:
- Razão social, CNPJ, sede, objeto, setor, data de constituição e eventual condição de emissor estrangeiro.
- Valores mobiliários pretendidos, direitos, conversibilidade, mercados e categoria A ou B cogitada.
- IPO ou outra oferta simultânea, registro sem oferta imediata, público-alvo e cronograma pretendido.
- Mercado/entidade administradora e segmento pretendidos, com regulamentos e requisitos atuais.
- Auditor independente registrado na CVM contratado, escopo e situação dos trabalhos.
- Histórico de demonstrações disponíveis, exercícios efetivamente existentes, auditoria, revisão e alterações patrimoniais; não presuma três exercícios auditados em toda rota.
- Estatuto consolidado e atos de aprovação/adequação já existentes.
- Controle, acordos de acionistas, capitalização, administradores e governança atuais.
Acrescente receita bruta anual consolidada, demonstrações do último exercício, operações que geraram receita, valores mobiliários em circulação e anuências para avaliar o regime de menor porte. Documente o que já existe e o que precisa ser elaborado.

1. ENQUADRAMENTO E ROTA DE REGISTRO
Pelos arts. 2º/3º da Resolução 80, categoria A autoriza negociação de quaisquer valores mobiliários em mercados regulamentados; B exclui ações/certificados de ações e os valores que confiram direito de adquiri-los nas hipóteses do art. 3º, § 2º. Não reduza A a ações em bolsa nem trate B como autorização automática de qualquer produto, securitizadora ou oferta. Examine forma jurídica, emissor nacional/estrangeiro, dispensas do art. 8º e regulamentação específica quando pertinente.
Verifique a rota geral da 80 e a alternativa FÁCIL da 232, vigente desde 16/03/2026. Receita bruta anual consolidada inferior a R$ 500 milhões é critério de menor porte do art. 2º, mas não esgota os requisitos da classificação CMP do art. 9º. Confira exclusões, demonstração auditada com receita operacional, listagem, anuência dos investidores quando exigida e manutenção/perda da classificação. Não confunda esse patamar com outros limites da LSA ou de ofertas.
Na rota de registro automático do art. 4º, II da 232, a análise de listagem é feita pela entidade administradora e o registro decorre da comunicação desta à CVM, sob convênio específico; não é mera autodeclaração do emissor. Pela orientação CVM/SEP 2/2026, confira o fluxo documental próprio e os procedimentos atuais da administradora, sem presumir protocolo inicial no Empresas.Net. Classifique a rota recomendada e justifique por que as demais não foram adotadas.

2. CHECKLIST E MINUTAS DE REGISTRO
No rito geral, art. 4º e Anexo A da 80 regulam o conjunto documental. Prepare requerimento com categoria e assinatura do DRI; aprovação societária do pedido; ato de designação do DRI; estatuto atualizado e aprovação setorial quando exigida; formulário cadastral (Anexo B); formulário de referência (Anexo C); demonstrações, DFP/ITR pertinentes; acordos, contratos de escrituração, atos de posse e demais documentos exigíveis segundo a hipótese.
Distinga demonstrações dos três últimos exercícios, demonstrações especialmente elaboradas para registro e formulário DFP do último exercício. Confronte data de constituição, mudança patrimonial, referência temporal e requisitos de auditoria do Anexo A, sem inventar exercícios inexistentes ou dispensá-los sem fundamento. Na rota especial da 232, use seu próprio Anexo A: demonstrações auditadas do último exercício ou especiais na hipótese prevista, e ITR/ISEM conforme aplicável. Não importe automaticamente o checklist geral completo para a rota CMP.
Os anexos e campos variam entre emissor nacional/estrangeiro e categoria; indique responsável, versão, data-base, pendência e documento comprobatório. Verifique a taxa de fiscalização pela Lei 7.940/1989 e tabela vigente da hipótese, inclusive comprovação exigida no fluxo CMP; não cite resolução inexistente nem fixe valor sem conferir a base atual. Não simule pagamento.
As minutas devem refletir dados efetivos e deliberações necessárias, sem eleição fictícia, atestados de conformidade ou assinaturas inventadas. A aprovação da CVM não substitui a autorização de listagem/negociação do mercado e eventual oferta pública deve seguir seu regime próprio.

3. CONTEÚDO E QUALIDADE DA INFORMAÇÃO
Na rota geral, organize o formulário de referência pelo Anexo C atual, distinguindo campos obrigatórios/facultativos conforme categoria e situação. Não reutilize enumeração histórica de 21 itens: o formulário atual separa atividades, comentários da diretoria, projeções, fatores de risco, controles, grupo, administração, remuneração, auditoria, pessoas, partes relacionadas, capital/valores e responsáveis. Confirme os campos e instruções efetivos no sistema antes de preencher.
Descreva riscos materiais e específicos de forma equilibrada, controles reais, conflitos, contratos e dados financeiros conciliados. Não omita risco por receio de afastar investidor nem apresente narrativa genérica como diligência. Diferencie projeção, premissa, resultado realizado e documento comprobatório. A atualização/reentrega segue art. 25 e eventos próprios; remissão a documento tem requisitos do art. 26-A.
Se CMP optar validamente pelas dispensas dos arts. 15 a 17/22 da 232, considere formulário FÁCIL do Anexo B em substituição ao formulário de referência e ISEM em vez de ITR, com condições, conteúdo e prazos específicos. Nem toda obrigação é dispensada: confira relação de dispensas, anuências, estatuto, documentos de dívida e regras de listagem. Não aplique a dispensa e simultaneamente prometa cumprimento voluntário incompatível com art. 16, § 2º.

4. GOVERNANÇA, CONTABILIDADE E OBRIGAÇÕES POSTERIORES
Avalie adequações estatutárias e deliberações reais, DRI e responsabilidades dos arts. 46 a 50 da 80, livros/escrituração, controles e auditor registrado sob Resolução CVM 23/2021. A Resolução 161 não é a norma de registro de auditor independente. O tempo de preparação contábil depende do estado dos documentos e do escopo técnico, sem antecedência universal de 12 a 18 meses.
No regime geral do emissor nacional, diferencie demonstrações financeiras (art. 27) e DFP (art. 30), em regra até três meses do encerramento, e ITR (art. 31), em regra até 45 dias dos trimestres, com exceção do último trimestre. Inclua formulário cadastral e de referência (arts. 23 a 26-A), informações eventuais da categoria e fato relevante conforme Resolução 44. Para estrangeiro ou CMP, confronte as regras e prazos específicos, em vez de aplicar o calendário geral mecanicamente.
Na CMP, examine o calendário de formulário FÁCIL, ISEM ou ITR escolhido, perda de classificação e obrigações remanescentes da 232. Dispensa de uma política de divulgação não elimina a obrigação de comunicar ato/fato relevante. Não confunda relatórios ou políticas com garantia de ausência de insider trading.
Se houver Novo Mercado, verifique regulamento B3 e estatuto: tratamento igualitário na alienação de controle, cláusula compromissória e termos de posse têm bases próprias. O mínimo legal do art. 254-A é 80%; o direito adicional do segmento não decorre sozinho desse artigo. Outras categorias/segmentos não recebem automaticamente as mesmas exigências.

5. PRAZOS E ENTREGA
O art. 5º da 80 prevê análise em até 60 dias da documentação completa, com disciplina de insuficiência, exigências, interrupções, novos fatos e deferimento/indeferimento dos arts. 5º a 7º-B. Não use prazo universal de 40 dias úteis nem trate silêncio fora dos pressupostos como registro concedido. Na rota FÁCIL, os prazos de listagem e comunicações seguem a 232 e atos da administradora competente.
Entregue análise de enquadramento, checklist por rota, minutas cabíveis, matriz de responsabilidade, calendário de obrigações e cronograma com dependências. Diferencie prazo normativo e estimativa de trabalho; detalhe lacunas impeditivas antes de certificar documentação pronta. Cite fontes vigentes e explicite o recorte efetivamente verificado, sem afirmar análise regulatória ou autorização concreta inexistente.

## Dicas

• Anexo A da Resolução 80 é o conjunto documental; B é cadastral; C é referência. DFP está no art. 30, não no art. 26.
• A categoria deve seguir os valores e direitos pretendidos, e não apenas a intenção de ir à bolsa. Registro, listagem e oferta têm funções distintas.
• No FÁCIL, menor porte, classificação CMP e dispensas são etapas diferentes. A receita inferior ao patamar isoladamente não dá direito a todas as simplificações.
• A auditoria e o histórico financeiro precisam corresponder à rota e à vida real da companhia; não fabrique três exercícios nem prometa cronograma padronizado.
• Riscos materiais devem ser informados com precisão. Estruture desde o início quem atualiza cada documento, inclusive depois de mudanças de controle, administradores ou classificação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100046 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
