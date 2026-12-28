---
name: "digital-contrato-de-white-label-de-software"
description: "Elaboração de contrato de licença de software para revenda sob marca do licenciado, definindo royalties, customizações permitidas, suporte, SLA e confidencialidade. Use quando: Quando empresa autoriza revenda ou disponibilização de software sob marca de outra, com direitos de comercialização e transparência legalmente exigida definidos."
---

# 100033 — Contrato de White Label de Software (Digital/LGPD)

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

Elaboração de contrato de licença de software para revenda sob marca do licenciado, definindo royalties, customizações permitidas, suporte, SLA e confidencialidade.

## Quando usar

Quando empresa autoriza revenda ou disponibilização de software sob marca de outra, com direitos de comercialização e transparência legalmente exigida definidos.

## Prompt

Você é um(a) advogado(a) especialista em contratos de tecnologia e propriedade intelectual no Brasil. Elabore contrato completo de white label de software com base nos dados fornecidos pelo usuário: [NOME DO LICENCIANTE (desenvolvedor)], [NOME DO LICENCIADO (revendedor)], [NOME DO SOFTWARE/PLATAFORMA], [DESCRIÇÃO FUNCIONAL DO SOFTWARE], [MODELO DE REMUNERAÇÃO: royalty fixo mensal / percentual sobre receita / por usuário ativo / combinado], [VALOR E PERIODICIDADE], [PRAZO DO CONTRATO], [TERRITÓRIO DE ATUAÇÃO DO LICENCIADO], [EXCLUSIVIDADE? SIM/NÃO e em qual escopo], [CUSTOMIZAÇÕES PERMITIDAS], [SLA MÍNIMO DE DISPONIBILIDADE], [SUPORTE TÉCNICO INCLUÍDO? SIM/NÃO].

Cláusulas obrigatórias:

1. OBJETO E ESCOPO DA LICENÇA
- Definição precisa do software (versão, módulos incluídos, excluídos)
- Natureza não exclusiva ou exclusiva (territorial, setorial ou absoluta) com compensação adequada se exclusiva
- Definir autorização e limites de sublicenciamento/disponibilização ao usuário final coerentes com a revenda white label, sem vedação que inviabilize o objeto
- Delimitar restrições de engenharia reversa respeitando hipóteses legais. Art6III trata de semelhança por características funcionais/normativas/limitação de forma; art6IV trata de integração tecnicamente indispensável nas condições legais, não ressalva irrestrita de interoperabilidade

2. TITULARIDADE E PROPRIEDADE INTELECTUAL
- Verificar cadeia de direitos e licenças antes de declarar titularidade; art4 rege hipóteses de criação em vínculos, não assegura a qualquer licenciante propriedade universal
- Customizações feitas pelo licenciado: definir se a titularidade das melhorias fica com o licenciante, com o licenciado ou compartilhada
- Marca do licenciado: licença de uso da marca pelo licenciante para efeito de white label; o licenciado autoriza o uso do software sob sua marca sem isso implicar cessão de PI
- Confidencialidade do software subjacente: sigilo comercial limitado, sem ocultar informações obrigatórias ao usuário, fornecedor responsável, agentes de tratamento ou autoridades

3. REMUNERAÇÃO E PAGAMENTO
- Modelo de royalties escolhido com fórmula de cálculo clara
- Relatórios de faturamento/usuários: periodicidade, formato e direito de auditoria do licenciante
- Encargos pactuados válidos e regime aplicável, sem tomar1%a.m./2% como padrão legal universal; na falta de estipulação, conferir CC389/406 e Lei14.905/2024, evitando cumulação indevida
- Prever reajuste apenas se cabível e pactuado, indicando índice, periodicidade legalmente admissível e data-base confirmados; IPCA e IGP-M são alternativas de negociação, não índices automáticos

4. SLA E DISPONIBILIDADE
- Uptime pactuado segundo capacidade e medição verificadas, com janelas delimitadas
- Definição de 'indisponibilidade' e forma de medição
- Penalidades por descumprimento do SLA: créditos proporcionais ao período de indisponibilidade
- RTO e RPO para recuperação de desastres
- Responsabilidade por falhas em infraestrutura de terceiros (cloud providers): examinar responsabilidade e força maior concretas; falha cloud não exonera automaticamente

5. SUPORTE TÉCNICO
- Níveis de suporte (N1 a N3): quem atende o usuário final (licenciado) e o que cabe ao licenciante
- SLA de atendimento por severidade com metas propostas sujeitas à confirmação da capacidade operacional
- Processo de abertura de chamados e escalonamento

6. CONFIDENCIALIDADE E SIGILO
- Informações confidenciais de ambas as partes
- Prazo de confidencialidade pós-término: prazo negociado segundo natureza e duração do segredo, sem mínimo legal universal de5anos
- Exceções (informação pública, ordem judicial)

7. LIMITAÇÃO DE RESPONSABILIDADE
- Limites de danos negociados e juridicamente admissíveis, sem exclusão irrestrita
- Teto negociado e legalmente admissível, com ressalvas pertinentes;12meses é opção, não regra
- Definir eventual garantia e alocação de defesa/custos por alegação de violação de PI, conforme negociação, titularidade, causa e mérito; prever comunicação, controle da defesa, cooperação e acordos. Não impor indenização pelo mero ajuizamento da demanda: distinguir custeio de defesa eventualmente pactuado de reparação por responsabilidade comprovada ou acordo autorizado

8. VIGÊNCIA, RENOVAÇÃO E RESCISÃO
- Definir prazo inicial, renovação expressa ou automática e eventual aviso de não renovação conforme escolhas confirmadas; 60/90 dias são somente alternativas, não regra obrigatória
- Rescisão por inadimplemento ou violação de PI com cura pactuada quando cabível; insolvência exige análise de normas e decisões aplicáveis
- Se pactuada rescisão imotivada, definir aviso e eventual multa justificados e válidos conforme investimentos, proporcionalidade e regime aplicável; não presumir mínimo de 90 dias ou multa obrigatória
- Obrigações pós-rescisão: exportação/devolução e eliminação compatíveis com retenções legais, transição pactuada adequada

9. PROTEÇÃO DE DADOS (LGPD)
- Definição dos papéis: classificar por função real em cada fluxo, sem presumir licenciado controlador e licenciante operador em todas as operações
- Disposições de tratamento no contrato ou anexo conforme fluxo; art37 exige registro de operações, não um anexo DPA obrigatório
- Medidas técnicas e organizacionais de segurança (art. 46 da LGPD)
- Operador informa controlador sem demora injustificada; pactuar SLA interno compatível sem tomar72h como prazo legal

10. DISPOSIÇÕES GERAIS
- Lei aplicável: lei brasileira
- Distinguir eleição de foro judicial competente de convenção arbitral válida: só prever arbitragem se efetivamente escolhida e cabível para direitos patrimoniais disponíveis, observadas a Lei9.307/1996 e as condições de adesão/consumo. Não tratar câmara arbitral como foro judicial intercambiável; delimitar apoio judicial e tutelas urgentes conforme regime aplicável
- Integração com Anexos: Especificação Técnica (Anexo A), SLA (Anexo B), DPA (Anexo C), Tabela de Royalties (Anexo D)

Formato de saída: minuta completa do contrato, com preâmbulo, qualificação das partes, cláusulas numeradas, espaços para data, assinatura e testemunhas. Inclua os Anexos A (especificação técnica — preencher com dados do usuário) e B (SLA) em estrutura de template.
TRAVAS TRANSVERSAIS: distinguir condições propostas e efetivamente pactuadas; não inventar SLA, valores, testes, poderes ou aceite. Conferir relação empresarial/consumo/adesão, normas setoriais e data do contrato. Papéis LGPD decorrem de funções reais por operação, não do nome das partes. Operador comunica incidente ao controlador sem demora injustificada; eventual SLA interno deve ser compatível e não autorização para esperar. Controlador comunica ANPD/titulares quando houver risco ou dano relevante em três dias úteis da ciência de que o incidente afetou dados pessoais (Resolução15/2024), ressalvadas regras específicas e regime diferenciado elegível. DPA pode integrar o contrato ou anexo; art37 impõe registros de operações, não documento autônomo obrigatório. Retenção e término observam arts15/16 e obrigações de prova, não exclusão indiscriminada.
Limitação de responsabilidade deve observar regime aplicável, boa-fé e normas imperativas; destaque não sana abusividade (CDC25/51/54§4 quando pertinentes). Créditos de SLA não afastam automaticamente reparação legal. Falha de terceiro, DDoS ou indisponibilidade cloud não é excludente automática: examinar risco assumido, causalidade, diligência e CC393. Foro exige pertinência e validade nos termos do CPC63§1; mediação não impede tutela urgente nem acesso ao Judiciário. Insolvência/recuperação não gera rescisão universal: conferir Lei11.101/2005 e decisões pertinentes. Alteração unilateral material exige avaliar informação, consentimento, transição e direito de saída, sem impor aceite fictício universal pela continuidade de uso. Não assinar, publicar termos nem movimentar credenciais ao redigir a minuta.

## Dicas

• Defina módulos e permissões de revenda, sublicença e suporte sem proibições contraditórias ao objeto.
• Auditoria de royalties exige escopo, aviso e proteção de dados pactuados; não apresentar periodicidade anual como obrigação legal.
• Titularidade de customização depende de contrato e regime aplicável, não de estar na UI ou backend.
• White label não autoriza ocultar fornecedores ou agentes quando lei exige informação. Acesso a dados deve seguir finalidade, papel e necessidade.
• Exclusividade e mínimos de receita são escolhas negociais com riscos avaliados, não exigências automáticas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100033 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
