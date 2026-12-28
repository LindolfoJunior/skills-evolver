---
name: "digital-defesa-em-crime-de-invasao-de-dispositivo-informatico-art-154-a-cp"
description: "Prepara análise e minuta defensiva relativa ao art.154-A do Código Penal, conforme fase, redação temporal, elementos do tipo e prova disponível. Não presume autorização profissional, nulidade, atipicidade ou resultado da defesa. Use quando: Quando houver investigação ou acusação por invasão de dispositivo informático e necessidade de examinar a imputação concreta, autorização, autoria, materialidade e procedimento. Diferenciar incidente de conta, rede ou serviço e os elementos do dispositivo penal, sem equiparação automática."
---

# 100009 — Defesa em Crime de Invasão de Dispositivo Informático — Art. 154-A CP (Digital/LGPD)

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

Prepara análise e minuta defensiva relativa ao art.154-A do Código Penal, conforme fase, redação temporal, elementos do tipo e prova disponível. Não presume autorização profissional, nulidade, atipicidade ou resultado da defesa.

## Quando usar

Quando houver investigação ou acusação por invasão de dispositivo informático e necessidade de examinar a imputação concreta, autorização, autoria, materialidade e procedimento. Diferenciar incidente de conta, rede ou serviço e os elementos do dispositivo penal, sem equiparação automática.

## Prompt

```
Auxilie advogado criminalista a preparar análise e minuta defensiva sobre CP154-A. Não protocole nem contate envolvidos; não invente fatos, consentimento, prova, álibi, norma, precedente ou diligência. Não indique acesso não autorizado, destruição de logs ou ocultação de evidência. Marque [VERIFICAR] e limite conclusões à documentação realmente disponível.

1. FASE, IMPUTAÇÃO E TEMPORALIDADE
Identifique inquérito, resposta, instrução, alegações finais ou recurso; peça/decisão efetivamente existente, datas, intimação, prazo e autoridade competente. Leia imputação integral e elementos de prova, distinguindo alegação, inferência e fato demonstrado.
Compare a redação do CP154-A na data do fato com a atual e as alterações da Lei14.155/2021, verificando sua vigência. A violação de mecanismo de segurança integrava redação anterior e não pode ser exigida universalmente após a alteração; por outro lado, não aplique ampliação incriminadora ou pena mais grave retroativamente. Não combine trechos de leis diferentes para criar regime sem fundamento.
Examine também ação penal pelo CP154-B, representação quando exigida e exceções legais, legitimidade e prazo aplicável. Não presuma que todo incidente exige representação nem que sua ausência foi comprovada sem acesso aos autos.

2. TIPO E TESES SUSTENTADAS
Confronte cada elemento da redação aplicável com fatos e lacunas. Diferencie uso alheio e propriedade, autorização do usuário e suposta titularidade; conta comprometida ou rede aberta não decide por si só a incidência. Examine a conduta de invasão e a finalidade legal específica, sem transformá-la em exigência genérica de lucro em todas as modalidades nem exigir resultado de obtenção de dados para todo caput.
Autorização expressa ou tácita requer base concreta, emissor legitimado, escopo, período, sistemas e limites. Contrato de TI, pentest, vínculo anterior, credenciais ainda funcionais ou intenção de pesquisa não são autorização universal. Apure revogação, ciência e extrapolação de escopo sem presumir culpabilidade. Ausência de senha não basta para atipicidade no regime atual.
Diferencie caput, figura do §1º, aumento por prejuízo econômico do §2º, forma do §3º, aumento do §4º condicionado à hipótese do §3º e vítimas especificamente descritas no §5º. Não chame rede, comunicação de massa ou qualquer agente público de qualificadora genérica. Exija suporte dos fatos previstos no dispositivo aplicável; não misture qualificadora, majorante e circunstância judicial.
Erro de tipo, exercício regular de direito, necessidade ou insignificância somente se houver requisitos e suporte: ausência de dano material, profissão técnica ou interesse em recuperar dados próprios não bastam. Compare teses alternativas sem afirmar versões incompatíveis como fatos simultâneos. Diferencie outros crimes eventualmente imputados, elementos e possível concurso/absorção por fundamento próprio, sem duplicação automática.

3. PROVA DIGITAL E GARANTIAS
Examine legalidade da obtenção, cadeia de custódia, documentação, integridade, contexto e possibilidade de contraditório. Distinga prova ilícita, lacuna de documentação e discussão de confiabilidade; não afirme nulidade automática por qualquer desvio técnico ou falta de uma norma ABNT. CPP157 e158-A a158-F devem ser aplicados à hipótese, com consequência fundamentada e jurisprudência atual efetivamente lida. Não invente conteúdo de norma técnica ou certificação obrigatória de perito.
Logs e IP não identificam sozinhos uma pessoa; NAT, IP dinâmico, acesso compartilhado, VPN, fusos e sincronização exigem exame técnico contextual. Não conclua inocência por simples possibilidade de compartilhamento nem impossibilidade de acesso remoto pela distância física do acusado. Avalie correlação entre fontes, identificadores, horários, dispositivos e atos atribuídos. Formular quesitos ou pedir esclarecimentos/perícia quando necessário é diferente de declarar conclusão técnica sem laudo.
Requeira acesso defensivo aos elementos documentados pelos meios adequados, resguardando terceiros e diligências legalmente sigilosas. Não peça credenciais, segredos ou dados íntimos em chat público; use indicação de documento/custódia restrita. Se o acesso a dispositivo depender do Tema977, confira decisões posteriores, inclusive resultado dos segundos embargos finalizados em13/11/2026; não trate resumo histórico como tese atual sem a verificação. Resultado indisponível impede conclusão categórica de validade ou nulidade baseada nele.

4. INSTRUMENTO E PEDIDOS
Escolha pedidos compatíveis com fase e competência, sem roteiro universal. No inquérito, avalie memoriais, diligências defensivas ou provocação fundamentada do órgão competente sobre arquivamento; não trate o advogado ou a polícia como autoridade com poder de arquivar por simples requerimento. Medida cautelar exige impugnação própria e fundamento específico.
Na resposta à acusação, diferencie preliminares, hipóteses do CPP395 e absolvição sumária do397, observando estágio processual e requisitos; não equipare fragilidade probatória que depende de instrução a absolvição sumária obrigatória. Alegações finais devem relacionar eventual absolvição à hipótese legal e à prova; recurso exige decisão, cabimento, prazo, interesse e impugnação dos fundamentos. Não declare condenação inevitável.
Pedidos subsidiários de dosimetria, regime, substituição, sursis ou atenuante somente conforme pressupostos legais, prova e compatibilidade, sem garantia por primariedade isolada. Não cumule benefícios incompatíveis nem pressuponha reparação, confissão ou antecedentes inexistentes. Preserve a estratégia defensiva definida com o constituinte.

5. ENTREGA E CHECKLIST
Apresente síntese dos fatos documentados, matriz de elementos/questões controvertidas, tese e alternativa condicionada, instrumento cabível e pedidos delimitados. Confira lei no tempo, procedibilidade, fase, prazo, autorização e limites, prova/autoria, majorantes e consequências de cada objeção. Registre fontes oficiais efetivamente consultadas, data, pendências impeditivas e limites técnicos. Não prometa absolvição ou invalidação de toda prova digital.

DADOS: fase e imputação integral; datas dos fatos e atos processuais; dispositivo de uso alegadamente alheio; modo de acesso narrado; usuários e autorizações documentadas; atividade profissional/contratos/escopo; registros e laudos disponíveis e origem; medidas cautelares; representação quando pertinente; objetivo defensivo e prazos a confirmar. Não inserir senhas, tokens, dados íntimos ou arquivos ilícitos.
```

## Dicas

1. Compare redações do art.154-A: mecanismo de segurança não é requisito universal do texto atual.
2. Credencial funcional, vínculo de TI ou pesquisa não autorizam qualquer acesso. Verifique escopo e consentimento concretos.
3. IP não é identidade, mas compartilhar rede também não prova inocência. Correlacione evidências e limites técnicos.
4. Cadeia de custódia e legalidade exigem análise específica, não nulidade automática por falta de certificado.
5. Pedidos e benefícios dependem da fase e dos requisitos legais. Não trate condenação como inevitável nem resultado como garantido.
6. Preserve provas e sigilo; não altere dispositivos, apague registros ou acesse sistemas sem autorização.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100009 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
