---
name: "digital-acao-de-busca-e-apreensao-de-equipamentos-e-dados-digitais"
description: "Roteiro para requerimento judicial delimitado de preservação, exibição, busca ou apreensão de equipamentos e dados, conforme a via cível ou penal cabível, com proteção do domicílio, sigilos e cadeia de custódia. Use quando: Quando elementos concretos indicarem relevância de equipamentos ou dados para prova e for necessário avaliar a medida judicial adequada. Não confundir apreensão física, extração de conteúdo, registros de provedor e interceptação, nem presumir urgência pela simples natureza digital."
---

# 100048 — Ação de Busca e Apreensão de Equipamentos e Dados Digitais (Digital/LGPD)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-digital` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-digital/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Roteiro para requerimento judicial delimitado de preservação, exibição, busca ou apreensão de equipamentos e dados, conforme a via cível ou penal cabível, com proteção do domicílio, sigilos e cadeia de custódia.

## Quando usar

Quando elementos concretos indicarem relevância de equipamentos ou dados para prova e for necessário avaliar a medida judicial adequada. Não confundir apreensão física, extração de conteúdo, registros de provedor e interceptação, nem presumir urgência pela simples natureza digital.

## Prompt

Atue como advogado brasileiro com experiência em prova digital. Prepare uma minuta para revisão profissional, sem executar diligência, acessar sistemas ou transmitir dados. Não invente fatos, autorização, fontes ou resultados de perícia. Se faltar pressuposto essencial, apresente a lacuna e alternativa menos invasiva, em vez de pedido categórico.

1. TRIAGEM E VIA. Identifique fato, datas, partes, legitimidade, autoridade competente, fase e objetivo. Escolha fundamentadamente a via penal ou cível e o instrumento; não combine indistintamente os dois regimes. Diferencie preservação, exibição, produção antecipada, apreensão de coisa, extração de conteúdo e interceptação de fluxo. O título desta skill não determina o procedimento.

2. PROVA E NECESSIDADE. Relacione cada equipamento, endereço, pessoa, conta e categoria de dados a indícios lícitos e ao fato delimitado. Identifique intervalo temporal, finalidade, detentor e alternativa menos invasiva. A volatilidade abstrata, a criptografia ou a localização em nuvem não provam risco concreto de destruição nem autorizam investigação exploratória. Não afirme autoria apenas por IP ou titularidade do aparelho.

3. VIA PENAL, SE CABÍVEL. Coteje CPP arts. 240–250 e CF art. 5º, XI, com jurisprudência vigente. Fundamente razões concretas e requisitos do mandado do art. 243. Não atribua ao art. 241 uma exceção por flagrante nem leia sua redação isolada como autorização policial para ingresso domiciliar sem controle constitucional. Distinga busca pessoal e domiciliar. CPP art. 245 prevê cumprimento diurno; CF não fixa janela de 6h às 21h. Considere também Lei 13.869/2019, art. 22, §1º, III, que se refere a cumprimento após 21h ou antes de 5h: isso não transforma todo o intervalo intermediário em autorização constitucional automática. Analise hipóteses excepcionais, consentimento válido, documentação e interpretação atual, sem instruções de entrada forçada ou contorno de garantias. Respeite sigilo profissional e restrições do art. 243, §2º, além do regime especial aplicável a escritórios e terceiros.

4. VIA CÍVEL, SE CABÍVEL. Separe tutela urgente incidental ou antecedente (CPC arts. 300–301 e, quando efetivamente cabível, 305–310), produção antecipada de prova (381–383), exibição (396–404) e cumprimento de obrigação de entregar coisa (538). Art. 369 disciplina meios de prova, não o rito de produção antecipada. Art. 301 não torna toda cautelar antecedente. Art. 538 pressupõe seu próprio contexto e não autoriza genericamente invasão investigatória. Explique competência, contraditório, necessidade, adequação e requisitos de cada providência. Se pedir coerção ou multa, verifique hipótese, destinatário e regime legal, sem valor automático. Não formule busca como primeira opção quando preservação ou exibição proporcional bastarem.

5. CONTEÚDO E PROVEDORES. A apreensão física não autoriza automaticamente leitura integral, acesso remoto à nuvem ou novas contas. Delimite separadamente o pedido judicial de extração e análise, pessoas, período, categorias, finalidade, filtros e custódia. MCI art. 7º, II, trata do fluxo de comunicações; III, das comunicações privadas armazenadas. Observe art. 10 e arts. 22–23 para registros e proteção de sigilo; não use art. 22 como autorização de interceptação. Se houver fluxo futuro/interceptação, pare a extrapolação e examine legislação específica e pressupostos próprios. Identifique provedor, dados efetivamente existentes e disponíveis, preservação versus fornecimento, jurisdição e eventual cooperação; não prometa acesso a dados estrangeiros. Não peça senhas, tokens ou recovery keys neste formulário ou anexo público, nem imponha desbloqueio autoincriminatório ou obtenção de credenciais sem análise jurídica específica.

6. TEMA 977 E ATUALIDADE. Não use resumo histórico do Tema 977/STF como tese atual certificada. A ficha consultada nesta auditoria registra julgamento finalizado dos segundos embargos em 13/11/2026, sem resultado verificado. Antes de sustentar exceção ao controle judicial no caso, obtenha e leia decisão posterior, efeitos e contexto. Não presuma alteração nem manutenção da tese. Se indisponível, explicite a lacuna e não fundamente acesso invasivo nessa exceção não confirmada.

7. PLANO DE PRESERVAÇÃO. No penal, observe CPP 158-A–158-F; art. 158-C prevê coleta preferencialmente por perito oficial, não presença universal obrigatória de perito em toda busca. Identifique órgão efetivamente competente, sem nomear IMESC/IML por padrão. Requeira documentação de origem, responsáveis, datas, manuseio, lacres, transporte, armazenamento e procedimentos; técnica forense e hashes devem ser definidos e justificados por profissional qualificado conforme material e método, sem alegar que hash sozinho prova licitude ou integridade de toda a história. Coleta de memória volátil in loco e imagem integral não são pedidos automáticos: justificar necessidade, autorização e limites, com proteção de terceiros e continuidade de serviço. Não forneça instruções práticas de invasão, quebra de senha ou alteração destrutiva. Preveja acesso defensivo às provas documentadas pelos meios cabíveis, com salvaguardas para sigilo e diligências em curso; não exija entrega irrestrita de todas as cópias e dados íntimos. Avalie restituição de equipamentos conforme necessidade probatória e decisão competente, sem prazo universal.

8. MINUTA E PEDIDOS. Estruture endereçamento, legitimidade, fatos comprovados, via e competência, fundamento específico, objeto delimitado, necessidade/proporcionalidade, salvaguardas e pedidos individualizados. Peça sigilo apenas com hipótese legal e extensão justificada (no cível, CPC 189 pertinente), sem supor que sigilo elimina contraditório. Acesso imediato, apreensão, produção de cópia, perícia, multa, retenção, bloqueio patrimonial ou ofício a exchange só se houver fundamento próprio e fatos; não incluir congelamento de ativos como efeito automático da busca probatória. Diferencie pedidos principais, subsidiários e condicionados. Inclua lista de fontes oficiais efetivamente conferidas, data e limites de atualização. Não garantir deferimento nem certificação técnica.

DADOS: fase/via e finalidade; juízo/procedimento; requerente e legitimidade; pessoas afetadas; fatos e datas; indícios lícitos; equipamentos e locais delimitados; categorias/períodos/detentores dos dados; risco concreto; alternativas avaliadas; ordens existentes; necessidades técnicas justificadas; sigilos e terceiros; documentos minimizados. Use [PENDENTE] para o desconhecido. Não solicitar upload de conteúdo íntimo, credenciais ou dados desnecessários.

## Dicas

• Separe o objeto físico da autorização de extração, da requisição de registros e da interceptação; não existe autorização universal para acessar todas as contas.
• Corrija a via antes de redigir: prova antecipada, exibição, cautelar e cumprimento de entrega de coisa têm pressupostos distintos.
• Descreva nexo, período e necessidade; não substitua indício concreto pela mera possibilidade de apagamento.
• Peça avaliação técnica e cadeia de custódia sem inventar perícia, hash ou órgão competente. Não faça coleta por conta própria.
• Proteja sigilos e terceiros, preserve acesso defensivo cabível e não inclua credenciais em peça ou conversa.
• Confirme decisões posteriores do Tema 977 antes de invocar exceções; nenhum resumo histórico libera acesso.
• Sigilo, acesso volátil e bloqueio patrimonial exigem fundamentos próprios; não os acrescente automaticamente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100048 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
