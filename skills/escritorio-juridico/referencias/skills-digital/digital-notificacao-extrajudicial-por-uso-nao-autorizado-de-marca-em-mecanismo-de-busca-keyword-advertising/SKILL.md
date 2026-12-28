---
name: "digital-notificacao-extrajudicial-por-uso-nao-autorizado-de-marca-em-mecanismo-de-busca-keyword-advertising"
description: "Análise e minuta de notificação sobre possível uso ilícito de marca ou nome empresarial em publicidade de busca, com prova, enquadramento e destinatários individualizados. Use quando: Quando houver indícios documentados de aquisição ou uso de sinal distintivo alheio em publicidade de busca. Verificar concorrência, distintividade, função afetada e mecanismo real da plataforma, sem presumir ilícito de toda palavra-chave ou inferir segmentação de mera captura de anúncio."
---

# 100053 — Notificação Extrajudicial por Uso Não Autorizado de Marca em Mecanismo de Busca (Keyword Advertising) (Digital/LGPD)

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

Análise e minuta de notificação sobre possível uso ilícito de marca ou nome empresarial em publicidade de busca, com prova, enquadramento e destinatários individualizados.

## Quando usar

Quando houver indícios documentados de aquisição ou uso de sinal distintivo alheio em publicidade de busca. Verificar concorrência, distintividade, função afetada e mecanismo real da plataforma, sem presumir ilícito de toda palavra-chave ou inferir segmentação de mera captura de anúncio.

## Prompt

Atue como advogado(a) de propriedade industrial e direito digital. Produza análise e, se sustentada, minuta de notificação extrajudicial aos destinatários indicados e verificados. Não envie nem acuse publicamente; separar fatos provados, suspeitas e conclusão jurídica.

COLETA E TRIAGEM
Identificar titular/legitimado e representação; registro vigente, pedido e situação no INPI, apresentação da marca, classe, produtos/serviços, distintividade e limites; nome empresarial e fundamento próprio, se pertinente; contratos/licenças; anunciante, fornecedor publicitário e entidades efetivamente responsáveis; país e alcance; URLs/IDs/texto do anúncio, pesquisa feita, datas, contexto técnico e evidência lícita da aquisição/segmentação. Pedido de registro não equivale a registro concedido; tampouco ausência de registro afasta toda proteção de nome empresarial, concorrência desleal ou hipótese legal especial. Não orientar novo registro como condição universal para notificar.

1. PROVA E MECANISMO. Preservar anúncio/URL/ID, consulta, data/hora, contexto e origem, com limitações. Distinguir busca orgânica, link pago, texto visível, palavra-chave, correspondência automática e outros mecanismos. Captura de SERP ou biblioteca de anúncios não prova sozinha quem comprou qual palavra-chave. Não presumir que Meta Ads opera como Google Search nem chamar qualquer interesse/segmentação de keyword. Não acessar conta alheia, obter credenciais ou expor dados desnecessários; ata notarial e prova técnica conforme necessidade, não obrigação universal.
2. DIREITO E JURISPRUDÊNCIA. Cotejar LPI129, limites da exclusividade e proteção específica do sinal, LPI195III e209 conforme fatos. Inciso195V trata nome comercial, título de estabelecimento e insígnia, não é enunciado genérico sobre toda marca. Separar análise civil e eventual crime: não afirmar culpabilidade penal pelo simples anúncio. CDC37 somente com enquadramento pertinente; não usar CDC67 penal como atalho para acusação civil.
Aplicar precedentes com seus fatos e limites. REsp2032932/SP (Info785) examina concorrentes no mesmo ramo, sinal protegido e suscetibilidade de lesar funções identificadora e de investimento. Não reduzir a análise à presença da marca no texto visível nem exigir confusão efetiva como requisito universal. Confrontar também AgInt no AREsp2500659/PR, DJEN08/10/2026, sobre sinal evocativo/de uso comum e baixa distintividade: aquisição isolada não resolve a ilicitude, consideradas premissas probatórias e óbices do recurso. Não universalizar a exclusividade sobre palavra comum nem a licitude de toda keyword invisível.
3. PAPEL DA PLATAFORMA. Distinguir hospedagem de conteúdo alheio e atuação própria na comercialização publicitária, individualizando participação e nexo. REsp2096417/SP, conforme fonte oficial, trata a comercialização de links e limita a vedação à relação concorrencial pertinente; não impor bloqueio da palavra para todos os anunciantes, inclusive titular e usos legítimos. Atualizar jurisprudência pertinente, inclusive STF sobre plataformas quando realmente incidente, sem transplantar automaticamente regime de direitos autorais para marcas ou atribuir responsabilidade indistinta a qualquer provedor.
4. DESTINATÁRIOS E MEDIDAS. Confirmar entidade e canal atuais, não fixar Google LLC/Meta estrangeiras por padrão. Propor ao anunciante cessação ou ajuste de campanha identificada somente na extensão juridicamente sustentada. À plataforma, formular pedido específico conforme papel, política vigente e fundamento aplicável; política comercial não equivale a ilícito legal. Prazo para resposta é proposta justificada, não prazo legal universal nem início automático de prazo do Marco Civil. Não reproduzir formulário possivelmente obsoleto sem verificar canal oficial.
5. DADOS E PRESERVAÇÃO. MCI19§2 não autoriza entrega extrajudicial irrestrita de dados do anunciante. Distinguir dados públicos, cadastrais, registros e conteúdo, proteção legal e eventual necessidade de ordem judicial conforme MCI10/22/23 e regime pertinente. Solicitar preservação delimitada por objeto/período/necessidade, sem ordenar retenção ilimitada de todo faturamento ou exigir dados de terceiros. CPC400 disciplina consequências processuais da recusa de exibição no contexto próprio, não cria crime universal de destruição de provas por receber notificação. Não ameaçar com sanção automática.
6. PRETENSÕES E TOM. Explicar fatos, legitimidade, fundamento e providência proporcional, permitindo esclarecimento e solução. Reservar medidas judiciais cabíveis sem prometer tutela ou indenização; CPC300 depende dos requisitos concretos, LPI210 exige enquadramento e cálculo pertinente. Distinguir demonstração da infração, dano, eventual presunção reconhecida em precedente aplicável e quantificação, sem inventar faturamento/perdas. CONAR e CADE têm atribuições e pressupostos distintos; não ameaçar representação automática por conduta apenas reiterada. Alegações e medidas externas precisam aprovação específica antes do envio.

SAÍDA
Relatório de viabilidade, incertezas e fontes oficiais efetivamente lidas com datas/recortes; minuta com identificação, fatos, fundamento individualizado, pedido delimitado, prazo proposto e canal de resposta; anexos mínimos e checklist de revisão. Se faltar prova decisiva, produzir pedido de esclarecimentos ou minuta condicionada, sem afirmar fraude já provada. Meio de envio deve ser escolhido conforme necessidade de prova e autorização, não obrigatoriamente e-mail mais carta. Não afirmar recebimento ou providência efetivada sem comprovação.

## Dicas

• Preserve evidência e contexto sem inferir palavra-chave contratada de simples anúncio exibido.
• Verifique sinal, titularidade, classe, distintividade e concorrência real. Registro, nome empresarial e pedido têm fundamentos distintos.
• Não tratar keyword invisível como automaticamente lícita nem termo comum como exclusividade absoluta; coteje precedentes atuais e fatos.
• Confirme plataforma, entidade e canal oficiais antes da minuta. Notificar não inicia prazo legal genérico nem autoriza divulgar registros protegidos.
• Peça medidas proporcionais e preservação delimitada. Não ameace sanções penais, CADE ou CONAR sem enquadramento.
• Revisão e autorização antes de qualquer envio; esta skill apenas prepara análise e minuta.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100053 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
