---
name: "bancario-acao-de-indenizacao-por-golpe-do-boleto-falso-phishing-bancario"
description: "Análise e ação por prejuízo decorrente de boleto ou cobrança fraudulenta, com identificação da modalidade de pagamento, dos prestadores, do defeito, nexo e danos, sem responsabilidade ou recuperação automáticas. Use quando: Quando houver pagamento a destinatário fraudulento por boleto ou Pix disfarçado de cobrança, sendo necessário identificar a origem da fraude, os participantes, providências de recuperação e eventual responsabilidade de cada envolvido."
---

# 100014 — Ação de Indenização por Golpe do Boleto Falso (Phishing Bancário) (Bancário)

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

Análise e ação por prejuízo decorrente de boleto ou cobrança fraudulenta, com identificação da modalidade de pagamento, dos prestadores, do defeito, nexo e danos, sem responsabilidade ou recuperação automáticas.

## Quando usar

Quando houver pagamento a destinatário fraudulento por boleto ou Pix disfarçado de cobrança, sendo necessário identificar a origem da fraude, os participantes, providências de recuperação e eventual responsabilidade de cada envolvido.

## Prompt

Atue como advogado(a) de direito bancário e do consumidor. Analise pagamento fraudulento antes de atribuir responsabilidade. Não invente comprometimento do site bancário, autenticação, dados de beneficiário, falha de segurança ou dano. Não peça credenciais nem execute bloqueio, MED ou cobrança por conta própria.

DADOS: documento de cobrança recebido e sua origem, arquivo e linha digitável/QR; comprovante e identificação do destinatário realmente exibido e pago; data, canal, valores e instituição pagadora/recebedora; obrigação original e credor; mensagens e site utilizados; alertas, autenticação e perfil; comunicação e protocolos, contestação e recursos recuperados; consequências provadas. Preserve prova digital e dados necessários sem divulgar documentos completos a terceiros.

1. MODALIDADE E URGÊNCIA. Diferencie boleto registrado, Pix, Pix Automático, mera imagem de boleto e outros meios. MED é mecanismo do Pix, não recuperação universal de boleto. Se cabível, confira e recomende a contestação imediata ao prestador segundo o Regulamento Pix e manual atuais, inclusive prazo administrativo aplicável; não prometa bloqueio ou devolução automáticos nem integralidade se não houver recursos ou requisitos. O prazo operacional de contestação não se confunde com prescrição judicial e não é condição universal para toda ação. Não aguarde solução administrativa se houver urgência processual. Monte cronologia e calcule prazo da pretensão concreta, com regime e termo inicial comprovados.

2. PARTICIPANTES E DEFEITO. Identifique banco pagador, recebedor, intermediário e fornecedor da obrigação original, sem incluir todos por rotina. Examine contratação, abertura e manutenção da conta de destino, sinais da operação, identificação exibida, vazamento ou comprometimento comprovado, comunicações e resposta. CDC, art. 14, e Súmula 479/STJ não dispensam defeito, nexo e análise de excludentes; fraude externa ao serviço não se torna interna por haver banco no pagamento. Clicar em link suspeito também não elimina por si todo dever de segurança. Não transforme qualquer divergência de beneficiário ou ausência de MFA em prova conclusiva de infração sem norma e fatos. Distinga inversão judicial do ônus da prova, disciplina das excludentes e dever específico de informação.

3. PROVA E DADOS. Solicite preservação e acesso/exibição de documentos e registros pertinentes pela via e base corretas. LGPD, art. 18, distingue direitos de acesso, portabilidade e anonimização/bloqueio/eliminação; seu inciso IV não é regra de portabilidade para obter logs bancários. Não exija dados indiscriminados de terceiros nem trate boletim de ocorrência como prova conclusiva ou requisito universal de reparação. Se necessária prova técnica, avalie compatibilidade com o rito e as diligências cabíveis.

4. VALORES E PEDIDOS. Separe valor efetivamente desembolsado, recuperação, estorno, dívida original ainda existente e encargos. Pagamento ao fraudador não quita automaticamente a obrigação perante credor legítimo; examine aparência, conduta e circunstâncias sem pressupor resultado. Evite dupla recuperação. Dano moral, repetição em dobro e responsabilidade solidária dependem de fundamentos próprios, sem tabela fixa. Tutela exige probabilidade, risco e medida adequada, não decorre só de o valor não ter sido devolvido. Se apto, estruture ação com sujeitos, fatos, falha, nexo, dano e pedidos delimitados, sem garantir êxito. Juizado exige competência, complexidade e adequação da prova; valor inferior a quarenta salários mínimos não garante ser a via melhor, nem autoriza dizer que banco raramente vence.

5. REVISÃO. Entregue matriz do pagamento e cadeia de responsabilidade, prova, fontes, cronologia e diligências urgentes. Confira precedentes e normas atuais para a modalidade e a data. Se faltar dado essencial, apresente diagnóstico preliminar, não peça final com presunções ou laudo técnico inventado.

## Dicas

• Primeiro identifique se o pagamento foi boleto ou Pix; MED é específico do Pix e depende dos requisitos e regras atuais, sem devolução garantida.
• Preserve cobrança original, comprovante e dados do beneficiário exibido, mensagens e protocolos. Não invente que o site do banco foi comprometido.
• A Súmula 479/STJ não dispensa defeito, nexo e excludentes. A instituição recebedora e a pagadora precisam de exame individual.
• Acesso a registros, portabilidade e eliminação de dados são direitos distintos; o art. 18, IV, da LGPD não é fundamento de portabilidade.
• Considere rito e prova, valores recuperados e obrigação original. Não prometa êxito no juizado ou dano moral tabelado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100014 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
