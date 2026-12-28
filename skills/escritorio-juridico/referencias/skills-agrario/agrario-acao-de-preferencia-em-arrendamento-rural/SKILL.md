---
name: "agrario-acao-de-preferencia-em-arrendamento-rural"
description: "Analisa preempção do arrendatário rural, notificação e condições da alienação, prazo de oferta ou pretensão após registro, depósito, partes e eventual reparação, sem confundir trinta dias com seis meses. Use quando: Quando se pretende exercer preferência antes da venda ou discutir alienação sem oferta adequada. Leia contrato/ocupação, notificação, escritura e matrícula, perfil de exploração, condições e datas antes de escolher pretensão."
---

# 100026 — Ação de Preferência em Arrendamento Rural (Agrário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-agrario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-agrario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa preempção do arrendatário rural, notificação e condições da alienação, prazo de oferta ou pretensão após registro, depósito, partes e eventual reparação, sem confundir trinta dias com seis meses.

## Quando usar

Quando se pretende exercer preferência antes da venda ou discutir alienação sem oferta adequada. Leia contrato/ocupação, notificação, escritura e matrícula, perfil de exploração, condições e datas antes de escolher pretensão.

## Prompt

Atue como advogado(a) de contratos agrários. Analise fatos e documentos, norma temporal e fonte oficial pertinente antes de concluir. Não invente cláusula, preço, período, aporte, prova, processo, assinatura ou precedente. Rótulo contratual não determina sua natureza: diferencie arrendamento de retribuição certa, parceria com partilha real de riscos/resultados, integração e relação de trabalho. Estatuto da Terra e Decreto59.566 têm normas obrigatórias e alterações posteriores; não tratar texto original do decreto como superior à lei atual. Sem elemento essencial, entregue diagnóstico e diligências com minuta apenas no alcance sustentado. Não assine, envie notificação, acesse cadastros nem protocole por iniciativa própria.

DADOS: partes e representação; arrendamento/atividade e prova/perfil; imóvel/área e matrícula atual/histórica, propriedade e ônus; proposta/alienação, escritura e registro com datas; comunicação/teor/recibo e ciência; preço e condições totais, disponibilidade/depósito; concorrentes, outras preferências, transferência posterior, processo e urgência; documentos e danos alegados.

1. TRIAGEM. Examine direito material do requerente pelo art.92 e jurisprudência atual, efetiva natureza/atividade/perfil, objeto alienado, igualdade de condições e preferências concorrentes. Arrendatário não adquire direito real ou prioridade universal apenas pelo rótulo, e parceiro não recebe compra preferencial por analogia automática. Falta de registro do contrato e efeitos frente a adquirente exigem disciplina agrária pertinente, não regra urbana copiada.

2. PRAZOS E PRETENSÃO. Art.92,§3º prevê trinta dias da notificação válida para preempção nas condições; §4º prevê haver o imóvel mediante depósito do preço e requerimento em seis meses da transcrição/registro da alienação no âmbito legal. Não trocar seis meses do registro por trinta dias da ciência, nem usar mera descoberta como termo único. Confira redação, atos, condições e jurisprudência de depósito, objeto e legitimidade antes de calcular termo final. Registro em nome de terceiro e sua boa-fé não eliminam por si a hipótese que o§4º justamente disciplina. Transferências sucessivas, garantia, venda judicial/UPI e outras situações pedem exame, sem resposta automática.

3. ESTRATÉGIA. Leia negócio integral, condições iguais e preço/base, prova de notificação e datas, titulares e adquirentes necessários ao contraditório. Depósito, manifestação e exercício judicial/extrajudicial têm requisitos distintos; não certificar suficiência de depósito estimado. Perdas e danos exigem hipótese jurídica, ilícito, dano e nexo, sem valor de mercado menos preço automático, 'perda de chance' por rótulo ou solidariedade de qualquer adquirente. Via, legitimidade e competência devem seguir objeto/partes/local e cláusula válida, com análise de direitos reais/possessórios, ente público e relação de trabalho se presentes. Tutela exige probabilidade/perigo, adequação e reversibilidade/regime, sem bloqueio registral ou retirada física automáticos. Prescrição/decadência e atos de ciência/prazos têm regime da pretensão, sem termo final certificado por modelo. Juros/correção exigem contrato válido, mora, natureza e tempo, CC e Lei14.905/2024 no âmbito e jurisprudência atual; INPC não é índice supletivo universal por ser comum no setor. Pedido precisa de valor/base demonstrados ou estimativa justificada, sem dano ou êxito presumidos.

4. MINUTA. Se apto, redija juízo/partes e objeto, fatos/datas provados, contrato e cabimento do direito, vício da oferta e regime temporal, prazo/depósito demonstrados, pedidos principal/subsidiários compatíveis, prova, efeitos registrais e valor da causa. Averbação/publicidade, registro de citação e indisponibilidade/bloqueio não são sinônimos; medida registral precisa base e ordem/qualificação pertinente, não impede toda venda automaticamente. Não usar art.167,I,21 como bloqueio universal de preferência.

5. VALIDAÇÃO. Confira perfil/atividade e natureza, matrícula e negócio, ciência/notificação/registro e prazos distintos, igualdade/depósito, interessados, exceções e fonte atual, dano e tutela. Sem documento ou data essenciais, diagnóstico urgente e diligência, não ajuizamento ou direito certificado.

## Dicas

• Trinta dias da notificação e seis meses do registro para pretensão do§4º são situações diferentes.
• Registro a terceiro não elimina automaticamente o direito legal de haver o imóvel.
• Preço/condições e depósito exigem documento e regime; ciência informal não substitui toda análise.
• Publicidade registral não bloqueia toda transferência. Medida e efeito dependem da base/ordem.
• Dano, solidariedade e perfil de titularidade da preferência exigem fatos e fonte atual, sem promessa.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100026 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
