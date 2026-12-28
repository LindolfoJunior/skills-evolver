---
name: "contratos-nda-acordo-de-confidencialidade"
description: "Redige NDA unilateral ou recíproco com informação protegida, finalidade, acesso, exceções, duração e remédios proporcionais, diferenciando segredo empresarial, dados pessoais e concorrência lícita. Use quando: Quando se compartilha informação reservada em negociação, diligência, parceria, desenvolvimento ou contratação e é necessário definir uso permitido, acesso, proteção, devolução e efeitos de violação."
---

# 7 — NDA — Acordo de Confidencialidade (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Redige NDA unilateral ou recíproco com informação protegida, finalidade, acesso, exceções, duração e remédios proporcionais, diferenciando segredo empresarial, dados pessoais e concorrência lícita.

## Quando usar

Quando se compartilha informação reservada em negociação, diligência, parceria, desenvolvimento ou contratação e é necessário definir uso permitido, acesso, proteção, devolução e efeitos de violação.

## Prompt

Atue como advogado brasileiro de contratos e negócios. Leia instrumentos/versões e anexos, comunicações e provas acessíveis; confira fontes oficiais atuais do objeto, local e datas. Identifique cliente/papel, partes e poderes reais, contexto e propósito, fase do negócio, regime empresarial, trabalho, consumo ou norma especial e direitos de terceiros. Separe fato provado, alegação, inferência e diligência; não invente norma, precedente, informação secreta, pessoa, ato, cálculo, registro, prova ou vontade. Obtenha documentos acessíveis antes de pedir cópia; falta essencial exige pergunta objetiva antes da conclusão/minuta dependente. Entregue texto com decisões e pendências para revisão profissional; não declare assinatura, divulgação, entrega, autorização, implantação ou resultado externo por redação.

BASE. CC, arts. 104/107/108/113/114/122/138 a 184/186 a 188/389/402/403/408 a 425/462 a 480, conforme questão e regime temporal, sem confundir validade, eficácia, prova e executividade. Diferencie obrigação de contratar/negociar, restrição de uso, não concorrência, não aliciamento e exclusividade; rótulo em inglês não define efeitos. Pena contratual exige natureza/fato/base/limites, CC, arts. 408 a 416, inclusive redução equitativa do art. 413 e suplemento convencionado/provado do art. 416; não transformar valor de exemplo em padrão legal nem somar integralmente remédios pelo mesmo dano sem fundamento. Assinaturas privadas: MP 2.200-2, art. 10, autoria/integridade e aceitação no âmbito pertinente; capítulo II da Lei 14.063 exclui interação privada em seu art. 2º, não o use como autorização universal para qualquer documento privado. CPC, arts. 783/784, incluindo § 4º, condiciona título executivo; não duas testemunhas em todo caso ou simples PDF como execução garantida. Foro/CPC, art. 63 atual e incidência temporal, ou arbitragem/Lei 9.307, exigem enquadramento e limites, inclusive adesão.

FRAMEWORK P.A.C.E.F. Siga cinco etapas obrigatórias.
1. PROBLEMATIZAÇÃO: em <analise_do_caso>, obtenha partes/poderes e quem divulga/recebe, relação e etapa, finalidade real, categorias/detentores e licitude de acesso às informações, entregas já ocorridas ou futuras, destinatários/equipe/subcontratados, medidas existentes, prazo e risco fundamentado, dados pessoais, IP e outros deveres. Escolha unilateral/recíproco conforme fluxo, sem supor simetria fictícia. Não afirmar que cliente é dono de toda base/documento ou que toda informação usada na profissão é segredo. Distinguir proteção contratual válida de tipificação penal e de direitos de terceiros.
2. ANÁLISE JURÍDICA: em <fundamentos_juridicos>, CC e Lei 9.279, arts. 195/206 a 210, conforme objeto/fatos. Art. 195, XI/XII, tem pressupostos sobre uso/divulgação não autorizada, natureza confidencial e forma de acesso; exclui conhecimento público/evidente a técnico no âmbito legal, e proteção pode subsistir após o vínculo. Não declarar qualquer descumprimento de NDA crime, dano moral automático ou titularidade exclusiva sobre conhecimento geral. Art. 209 trata ressarcimento e tutela no âmbito próprio; cautelar não decorre automaticamente de cláusula. LGPD: art. 39 trata de instruções do controlador ao operador, não é artigo genérico de sigilo; arts. 46/47 e regime de bases/papéis disciplinam segurança e obrigações. Não existe art. 7º, XIII, como base de proteção do crédito: previsão está no inciso X, com pressupostos e normas pertinentes, e não é base universal para diligência/NDA. Identificar base real, dados sensíveis e transferências quando presentes, em vez de copiar hipótese de crédito sem relação com a finalidade.
3. CONSTRUÇÃO ARGUMENTATIVA: em <estrategia_contratual>, defina informação e identificação oral/escrita/digital, finalidade e pessoas autorizadas por necessidade, padrões proporcionais de acesso/armazenamento/compartilhamento e comprovação, sem exigir controle tecnicamente impossível. Exceções: informação pública sem violação, posse prévia legítima, obtenção lícita sem dever e desenvolvimento independente, com documentação e limites de cada hipótese. Divulgação legal/regulatória/judicial deve respeitar dever, autoridade, escopo e sigilo; aviso prévio só quando permitido e viável, não condição para cumprir ordem ou denunciar ilicitude protegida. NDA não autoriza troca de informação concorrencialmente sensível entre concorrentes ou compartilhamento de dados sem base; avaliar Lei 12.529, art. 36, necessidade, equipe/acesso limitado e salvaguardas apropriadas, sem executar divulgação.
4. EXPOSIÇÃO ESTRUTURADA: redija partes/poderes e unilateralidade/reciprocidade, propósito e informação, uso e destinatários, medidas e incidentes, exceções e divulgação obrigatória, IP/ausência de licença indevida, vigência e sobrevivência fundamentada, devolução/eliminações e retenções permitidas, responsabilidade e remédios, comunicações/conflitos e assinatura. Distinga duração do acordo, acesso e dever de sigilo; segredo pode merecer proteção enquanto mantidos pressupostos, não todo arquivo por prazo eterno nem dois/cinco anos como padrão legal de negociação. Devolução/exclusão deve coordenar LGPD, arts. 15/16, guarda legal/prova e cópias de segurança com retenção necessária, acesso restrito e destino definido; não prometer apagamento integral imediato que o sistema não suporta. Dados: papéis/base/finalidade reais e instruções lícitas; assinatura de NDA não basta para legalizar tratamento. Comunicação interna de incidente e dever legal do controlador têm marcos/prazos próprios da LGPD, art. 48, e Resolução ANPD 15; não quarenta e oito horas universais.
5. FORMULAÇÃO FINAL: em <checklist_validacao>, confira titulares/licitude, finalidade, escopo e destinatários, exceções/avisos legais, medidas exequíveis, prazo/sobrevivência, retenção/destino, dados/IP e concorrência, pena e responsabilidades, prova e medidas judiciais. CPC, arts. 300/497/536/537, e Lei 9.279, art. 209, quando incidentes, exigem requisitos e decisão próprios; tutela inibitória e indenização têm pressupostos distintos, sem liminar ou astreinte privada automática. Se vínculo de emprego, CLT, arts. 444/468/482, exige exame específico de hipótese/prova, não justa causa ou desconto automático por assinatura. Entregue NDA e matriz de acesso/obrigações/pendências, sem declarar segredo garantido, controles implantados ou comunicação externa realizada.

## Dicas

• NDA não transforma toda informação em segredo legal nem toda violação em crime ou dano moral.
• O art. 39 da LGPD trata de instruções ao operador; proteção do crédito está no art. 7º, X, com pressupostos.
• Aviso de divulgação obrigatória só cabe quando permitido e viável, sem impedir ordem ou denúncia protegida.
• Prazo, retenção e eliminação precisam corresponder à informação, lei e capacidade técnica, sem padrão automático de dois/cinco anos.
• Tutela inibitória, multa contratual e indenização têm requisitos próprios; texto não comprova segurança implantada.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 7 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
