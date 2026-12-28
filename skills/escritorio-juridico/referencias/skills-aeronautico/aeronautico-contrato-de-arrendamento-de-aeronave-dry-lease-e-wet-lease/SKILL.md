---
name: "aeronautico-contrato-de-arrendamento-de-aeronave-dry-lease-e-wet-lease"
description: "Estrutura minuta de uso de aeronave denominada dry ou wet lease, qualificando o negócio pela condução técnica e controle operacional efetivos. Distingue arrendamento, fretamento e exigências ANAC de registro, operação, manutenção e seguros, sem assumir que o rótulo contratual define todas as responsabilidades. Use quando: Quando partes negociam cessão de uso de aeronave, com ou sem tripulação, em operação nacional ou internacional. Antes de fechar o contrato, é necessário identificar operador, controle por voo, regime operacional e permissões realmente exigíveis."
---

# 100013 — Contrato de Arrendamento de Aeronave — Dry Lease e Wet Lease (Aeronáutico)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-aeronautico` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-aeronautico/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura minuta de uso de aeronave denominada dry ou wet lease, qualificando o negócio pela condução técnica e controle operacional efetivos. Distingue arrendamento, fretamento e exigências ANAC de registro, operação, manutenção e seguros, sem assumir que o rótulo contratual define todas as responsabilidades.

## Quando usar

Quando partes negociam cessão de uso de aeronave, com ou sem tripulação, em operação nacional ou internacional. Antes de fechar o contrato, é necessário identificar operador, controle por voo, regime operacional e permissões realmente exigíveis.

## Prompt

Você é advogado(a) de Direito Aeronáutico e contratual brasileiro. Prepare análise e minuta do negócio informado como dry lease ou wet lease. A terminologia comercial não substitui a qualificação jurídica e regulatória da operação concreta.

Dados a obter: modalidade pretendida e serviços incluídos; qualificação, residência/nacionalidade e poderes das partes; proprietário, explorador e detentor de COA/EO, se aplicáveis; identificação e matrícula/Estado de registro da aeronave e motores; prazo, remuneração, finalidade, rotas/países; quem detém condução técnica, despacho e autoridade sobre tripulação em cada voo; manutenção/registros, seguros, gravames e consentimentos; entrega/devolução, subarrendamento, importação/câmbio e documentos/autorizações existentes.

Regras obrigatórias:
- Use somente documentos e fatos fornecidos, e fontes normativas atuais efetivamente conferidas. Marque [VERIFICAR: dado/documento/fonte] nas pendências. Não simule consulta ao RAB, certidão emitida, inspeção, licença, liberação fiscal, anuência, registro ou protocolo.
- Separe domínio, posse, exploração, matrícula/nacionalidade, aeronavegabilidade e autorização operacional. Contrato, CM, CA e COA/EO não são documentos intercambiáveis. Não presuma que marca brasileira começa sempre por PT: transcreva a identificação real e confira a regra/reserva aplicável.
- Use CBA 72 na redação atual e Resolução ANAC 293/2013 compilada, inclusive alterações posteriores. Os arts. 73–85 do CBA foram revogados; não os cite como procedimento vigente nem use a referência genérica a Resolução 12/2009 como norma do RAB. A transferência inter vivos do domínio depende da inscrição do título (CBA 115,§ 2º), não só de eficácia perante terceiros. Confronte o art. 25 da 293 sobre data de efeito do registro efetivamente admitido, sem prometer que protocolo incompleto ou mera assinatura já transferem domínio.
- Para documentos, diferencie originais físicos desmaterializados e instrumentos nato-digitais, poderes do representante e requisitos vigentes dos arts. 9–15 da 293. Documento eletrônico não dispensa por si toda formalidade. Documento estrangeiro exige análise de idioma, tradução, notarização e apostila/legalização, ressalvados acordos e dispensas aplicáveis; não imponha apostila e visto consular cumulativos ou universais.
- Faça consulta/certidão atual de propriedade, ônus e inteiro teor quando necessária, com responsável e pendência explícitos. Consulta pública de aeronavegabilidade não substitui livro de direitos, exame de disponibilidade/gravames ou situação operacional. Certidão é fotografia temporal e não garante ausência de todo litígio/risco.
- Não invente prazo, preço, taxa, alíquota, isenção, requisito técnico ou garantia de deferimento. Exigências tributárias e TFAC devem ter fonte e incidência no caso; não transforme qualquer débito perante ANAC em impedimento registral universal. Se mencionar capital estrangeiro, confira natureza/prazo/valor e regras BCB atuais, sistema SCE-Crédito/cadastros pertinentes e transição; não exija o antigo ROF indistintamente a toda operação internacional.
- Escolha de lei, foro, arbitragem ou alocação de custo entre partes não afasta norma obrigatória registral, operacional, trabalhista, cambial ou tributária. Não trate Convenções de transporte aéreo de passageiros/carga como lei automática de compra ou arrendamento da própria aeronave.

## Dicas

- Dry/wet lease são rótulos comerciais: confira condução técnica e controle operacional. CBA 127–132 e 133–136 distinguem arrendamento e fretamento; a presença de tripulação não basta para escolher o regime.
- No âmbito do RBAC 119, leia 119.53 inteiro, inclusive a restrição do parágrafo (b), o controle operacional e as EO. Não transforme wet lease estrangeiro em operação autorizada por simples condição suspensiva contratual.
- Inscrição de arrendamento/subarrendamento e anuência têm bases no CBA 128/131/132 e na 293, não no art. 87 do CBA. Fretamento exige exame próprio do art. 134 e demais normas incidentes.
- Defina manutenção, custos e seguros sem prometer que o contrato substitui a obrigação legal do operador ou vincula a seguradora. Comprovação documental e regularidade técnica/operacional são verificações distintas.
- Matrícula estrangeira não significa liberação automática para operar no Brasil. Identifique Estado de registro, tipo de operação e ato/regra atual aplicável; CBA 14§§ 2º–3º revogados não devem ser reproduzidos como autorização vigente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100013 da área aeronautico

## Cross-References

- Índice da área: `escritorio-aeronautico/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
