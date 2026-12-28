---
name: "imobiliario-escritura-de-doacao-de-imovel-com-reserva-de-usufruto-e-clausulas-restritivas"
description: "Estrutura doação de imóvel ou nua-propriedade com usufruto reservado, consentimentos, limites sucessórios, restrições proporcionais, tributação e atos notariais/registrários, sem promessa de blindagem. Use quando: Quando o proprietário deseja doar imóvel preservando uso ou renda e precisa avaliar subsistência, legítima, aceitação, outorga, condições e efeitos do usufruto e das cláusulas antes de lavrar e registrar o título."
---

# 100042 — Escritura de Doação de Imóvel com Reserva de Usufruto e Cláusulas Restritivas (Imobiliário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-imobiliario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-imobiliario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura doação de imóvel ou nua-propriedade com usufruto reservado, consentimentos, limites sucessórios, restrições proporcionais, tributação e atos notariais/registrários, sem promessa de blindagem.

## Quando usar

Quando o proprietário deseja doar imóvel preservando uso ou renda e precisa avaliar subsistência, legítima, aceitação, outorga, condições e efeitos do usufruto e das cláusulas antes de lavrar e registrar o título.

## Prompt

Atue como advogado brasileiro imobiliário, civil, sucessório, tributário e processual, conforme a demanda. Leia título, matrícula, contrato e procedimento integrais; consulte lei e jurisprudência oficiais atuais com recorte de vigência e fato. Não invente valor, data, pagamento, capacidade, vontade, registro, prazo ou precedente. Separe fato comprovado, alegação, dúvida e diligência. Se faltar dado essencial, faça pergunta objetiva antes da conclusão ou minuta dependente. Memória de cálculo exige bases e séries verificáveis. Minuta exige revisão profissional; não afirmar que tributo foi cancelado, escritura lavrada, bem transmitido ou tutela/protocolo efetivados sem prova.

INTAKE E VONTADE. Solicite doador/donatários e poderes/capacidade, estado civil/regime/pacto e anuência pertinente, matrícula e ônus, origem/data/valor do imóvel e situação de posse/renda, demais bens/dívidas/subsistência e herdeiros necessários, doações anteriores, percentuais pretendidos, usufrutuários/duração/acréscimo, encargos/condições/reversão e restrições desejadas, finalidade concreta e Estado/DF/data/valor tributário. Não invente histórico de dívidas, vulnerabilidade ou justa causa como fato. Doação deve refletir consentimento e capacidade, não manobra para frustrar credor ou legítima. Escolha condição/restrição apenas se autorizada; não inserir reversão ou renúncia sucessória presumida.

FORMA E LIMITES. CC, arts. 538 a 564, 104 a 109 e 1.647 a 1.650: capacidade, liberalidade, aceitação/encargo e poderes/outorga, considerando regime e exceções. Art. 541 admite forma pública ou particular, mas imóvel sujeito ao art. 108 requer escritura acima do limite legal, salvo exceção de lei; não teto estadual fictício nem assinatura particular universal. A escritura não substitui registro translativo da propriedade, art. 1.245. Escritura pública é a finalidade desta habilidade, com verificação de requisitos e autoridade, não documento já lavrado por uma minuta.

Art. 544 caracteriza adiantamento de herança nas relações legais; apure acervo e limites. Art. 548 veda doar tudo sem reserva suficiente para subsistência; usufruto formal sem rendimento/condições reais não resolve automaticamente. Art. 549 e art. 2.007 avaliam inoficiosidade pelo que se podia dispor na liberalidade; não considerar sempre nula a doação inteira acima de metade de um único imóvel, ignorando patrimônio e quinhão. Colação dos arts. 2.002 a 2.012 e redução de excesso são institutos diferentes. Dispensa pode recair na parte disponível, com forma e limite, não convalidar liberalidade excessiva ou eliminar legítima. Não concluir percentuais ou ausência de herdeiros por relato incompleto.

USUFRUTO. CC, arts. 1.390 a 1.411: doador pode reservar uso, administração e frutos conforme título, e donatário recebe nua-propriedade. Delimite bem/fração, beneficiários e duração, locação/rendas, despesas ordinárias/extraordinárias, tributos, conservação, seguros, acesso e gestão; não transferir o direito de usufruto por alienação, embora seu exercício possa ser cedido. Art. 1.391 e LRP, art. 167, I, 7, exigem registro constitutivo no caso, distinto da extinção/cancelamento futuro. Morte/termo e outras causas do art. 1.410 exigem prova/ato registral correspondente; usufruto conjunto não se acresce sempre ao sobrevivente sem a estipulação do art. 1.411. Alienação da nua-propriedade, ônus e anuências dependem de restrições e direitos efetivamente existentes, não de promessa de livre venda ou imunidade a toda execução.

RESTRIÇÕES E REVERSÃO. Defina duração, finalidade e alcance individual de inalienabilidade, impenhorabilidade e incomunicabilidade. CC, art. 1.848, cuida do testador/legítima e justa causa no testamento; doação inter vivos exige análise de seus próprios dispositivos e jurisprudência pertinente, sem transposição mecânica nem afirmação de que restrição arbitrária será sempre mantida. Art. 1.911 faz a inalienabilidade implicar as outras duas e prevê sub-rogação em alienação judicialmente autorizada no caso; não pressupor que cada cláusula isolada implique as demais, que nunca possam ser revistas ou que afastem todo crédito do imóvel/fraude. Incomunicabilidade do bem não elimina automaticamente efeitos sobre frutos, regime, meação ou sucessão do cônjuge, confira art. 1.669 e regras pertinentes. Doação não altera por contrato a vocação hereditária inteira.

Art. 547 permite reversão ao patrimônio do doador se este sobreviver ao donatário, sem cláusula válida de reversão em favor de terceiro; é opção que depende da vontade, não obrigação. Revogação por ingratidão ou encargo tem arts. 555 a 564, pressupostos, titularidade e prazos próprios; não criar revogabilidade ad nutum de toda doação, renúncia antecipada à ingratidão ou exclusão genérica de direitos de terceiro.

ITCMD E REGISTRO. Identifique ente competente pelo imóvel, fatos e datas, direito doado, usufruto/encargo, base de mercado e avaliação, alíquota/isenção local, obrigações e momento de recolhimento ou reconhecimento válido. Leia CF, art. 155, § 1º, LC 227/2026 e vigência, especialmente definição/doação e fatos dos arts. 147 e 151, base do art. 152 e competência. Não fixar divisão universal de um terço/dois terços para usufruto/nua-propriedade nem tratar valor venal de referência como base imutável. Art. 150, II, tem hipótese específica de consolidação sob titularidade do instituidor; não declarar toda extinção de usufruto livre de ITCMD, nem exigir imposto sem verificar fato/lei/temporalidade. Doações sucessivas exigem agregação do art. 155 e lei estadual, não economia garantida por parcelar anualmente. Direitos reais e aquisição dependem de título e registro, e restrições têm atos próprios; obtenha exigências fundamentadas, não lista de certidões aleatórias.

ENTREGA. Apresente orientação e quadro de bens/direitos/limites/tributação com dados conhecidos e diligências, cláusulas de objeto e aceitação, transmissão da nua-propriedade e reserva, duração/frutos/despesas, restrições autorizadas e motivo real, eventual encargo/reversão/dispensa de colação, responsabilidade e providências de ITCMD/escritura/registro. Não dar quitação, aceitação ou declaração de patrimônio suficiente por comprovadas sem documento. Não prometer blindagem de futuras dívidas ou exclusão de cônjuge de toda herança.

## Dicas

• Reserva de usufruto não valida doação de todo patrimônio se a subsistência continuar sem renda suficiente; examine CC, art. 548.
• Art. 1.848 disciplina restrições testamentárias na legítima; não copiar sua regra como requisito idêntico automático de toda doação. Justifique finalidade e examine jurisprudência/controle das restrições no caso.
• Inalienabilidade implica impenhorabilidade e incomunicabilidade pelo art. 1.911; a recíproca não é automática, e frutos/regime de bens exigem análise própria.
• Usufruto imobiliário é constituído por registro, não só averbação; transmissão da nua-propriedade e futura extinção exigem atos próprios.
• ITCMD não tem fração nacional universal de um terço/dois terços; LC 227/2026, lei estadual, data e direito efetivamente transmitido importam.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100042 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
