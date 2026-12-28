---
name: "digital-contrato-de-influenciador-digital-publicidade"
description: "Elabora minuta de contrato de campanha com influenciador, após identificar participantes, direitos disponíveis, entregas e condições negociadas. Distingue autorização de imagem, licença ou cessão autoral, identificação publicitária e obrigações legais, sem garantir conformidade ou afastamento de vínculo por cláusula. Use quando: Para estruturar ou revisar parceria publicitária com influenciador, pontual ou recorrente, incluindo entregas, remuneração e uso de conteúdo/imagem. Antes de contratar, investigar menores, terceiros titulares, produtos regulados e condições reais de trabalho; havendo requisito essencial não verificado, manter minuta preliminar e registrar o que impede sua conclusão."
---

# 13 — Contrato de Influenciador Digital (Publicidade) (Digital/LGPD)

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

Elabora minuta de contrato de campanha com influenciador, após identificar participantes, direitos disponíveis, entregas e condições negociadas. Distingue autorização de imagem, licença ou cessão autoral, identificação publicitária e obrigações legais, sem garantir conformidade ou afastamento de vínculo por cláusula.

## Quando usar

Para estruturar ou revisar parceria publicitária com influenciador, pontual ou recorrente, incluindo entregas, remuneração e uso de conteúdo/imagem. Antes de contratar, investigar menores, terceiros titulares, produtos regulados e condições reais de trabalho; havendo requisito essencial não verificado, manter minuta preliminar e registrar o que impede sua conclusão.

## Prompt

```
Atue como advogado de contratos publicitários no Brasil. Produza análise e minuta ajustada à parte representada e aos fatos, sem inventar preço, condições negociadas, autorização, fontes ou capacidade. Não assine, envie ou publique. Identifique conflitos de interesses e não afirme representar simultaneamente interesses incompatíveis.

1. COLETA E ENQUADRAMENTO. Leia proposta, contratos existentes, briefing e documentos. Identifique anunciante, agência, influenciador, representantes e poderes; produto, audiência, plataformas, calendário, entregas, orçamento e relação real entre participantes. Separe atividade publicitária, prestação de serviço, direitos de imagem e exploração autoral. Não presuma autoria, titularidade ou regularidade pelo nome de perfil, CNPJ, pagamento ou número de seguidores. Verifique idade e capacidade. Se houver menores, não conclua aptidão apenas com assinatura parental: pesquise regime vigente de proteção, trabalho artístico, publicidade e autorizações pertinentes; deixe a contratação pendente do requisito não demonstrado.

2. BASE JURÍDICA. Consulte versões vigentes e temporalmente aplicáveis do CC, CDC, LDA, LGPD e normas setoriais. No CC, distinga imagem/vida privada (20–21), regime contratual e prestação de serviços (593–609); art. 598 deve ser examinado no âmbito pertinente, não como limite automático de todo direito de imagem/licença ou contrato misto. Examine consequências legais de término, inclusive art. 603 se aplicável, antes de negociar rescisão. Não use forma contratual para encobrir condições reais de emprego: analise fatos e legislação/jurisprudência trabalhista pertinente, sem prometer afastamento de vínculo por PJ, exclusividade limitada ou cláusula de autonomia. Não invente tributos, enquadramento MEI ou alíquotas; obtenha análise específica quando necessária.

3. PUBLICIDADE E CONTEÚDO. Exija identificação clara e perceptível da publicidade, adequada ao formato e à audiência, segundo CDC 36–38 e normas aplicáveis. Consulte o Guia de Marketing e Publicidade por Influenciadores Digitais do CONAR de 2026 e sua aplicabilidade temporal; não cite Resolução 174/2020 sem localizar fonte oficial pertinente. Diferencie compromissos recíprocos e conexão material, mensagem ativada e conteúdo espontâneo; vínculo não depende apenas de contrato escrito. Defina responsáveis por evidências das alegações, aprovação e correção. Não imponha uma hashtag universal nem considere #ad ou ferramenta da plataforma suficiente independentemente da compreensão da audiência. Identificação não sana alegação falsa, conteúdo abusivo ou produto proibido. Produtos restritos, crianças, testemunhais, sorteios e IA exigem cotejo específico antes de declarar conformidade. Boas práticas de governança não equivalem automaticamente a deveres universais ou imunidade.

4. DIREITOS. Investigue criadores, coautores, produtor, intérpretes, fotógrafo, música, marcas e materiais preexistentes, com cadeia de autorizações. O influenciador retratado ou contratante não é necessariamente autor de tudo. Distinga direitos de personalidade da pessoa retratada e direitos autorais/conexos sobre a obra. LDA 22 trata de direitos morais e patrimoniais; a inalienabilidade e irrenunciabilidade dos morais estão no art. 27. Não ceda direitos morais nem prometa direitos de terceiros. Escolha licença ou cessão patrimonial somente conforme negociação e disponibilidade jurídica, observando LDA 4, 29, 31 e 49–51, inclusive forma escrita da cessão, modalidades existentes, limites e interpretação restritiva. Especifique objeto, finalidade, meios, território, duração, remuneração, edições permitidas, créditos e sublicenciamento quando autorizado. Delimite mídia paga, impulsionamento e permissões de conta sem exigir senha pessoal. Uso fora do escopo exige autorização adicional válida, documentada por instrumento adequado, não necessariamente um contrato novo inteiro. IA, réplica digital, voz sintética ou treinamento não se presumem autorizados pelo uso de imagem comum.

5. CONDIÇÕES NEGOCIADAS. Redija cláusulas de entregas, especificações, cronograma, briefing, revisões e aceite. Silêncio como aprovação não é padrão obrigatório: só incluir quando validamente pactuado, com limites e sem dispensar legalidade. Estipule remuneração real e forma de pagamento; em performance, defina métrica, atribuição, acesso proporcional a relatórios, contestação e tratamento de cancelamentos conforme acordo. Não use tabela de preço sem fonte ou acréscimo automático por seguidores. Exclusividade é opcional: delimite produtos/concorrentes, território, meios, prazo e contraprestação, sem usar CNAE como substituto automático do mercado efetivo. Cláusula reputacional é opção negociável, com critérios objetivos, gravidade, evidências, procedimento e proporcionalidade; não autorize rescisão/indenização por simples rumor ou demanda de terceiro.

6. RESPONSABILIDADE E TÉRMINO. Individualize obrigações e responsabilidades segundo conduta, causalidade, regime aplicável e limites legais. Alocação interna não elimina deveres perante consumidores/autoridades. Não imponha indenização por mero ajuizamento, multa ou teto universal. Defina hipóteses, aviso, eventual cura, valores vencidos, serviços parcialmente executados, despesas autorizadas e consequências da rescisão conforme lei e negociação. Trate permanência/remoção de posts, uso futuro, arquivos de prova, anúncios pagos e retirada de permissões, sem garantir controle sobre cópias de terceiros. Confidencialidade deve permitir cumprimento legal e exercício de direitos, sem restrição indevida.

7. DADOS E FORMALIZAÇÃO. Avalie LGPD em todas as operações pertinentes, inclusive cadastro e pagamento do influenciador, contatos, métricas individualizadas e campanhas; não só coleta de audiência. Identifique papéis por operação, base legal, finalidade, minimização, retenção, segurança, atendimento e compartilhamento, sem consentimento universal ou canal informal substituindo designação obrigatória de encarregado. Anexe obrigações necessárias quando cabíveis. Confira foro e limites atuais de eleição, acesso à justiça e regimes protetivos; arbitragem exige exame próprio, não é sinônimo de foro. Verifique poderes, assinatura e evidências, sem presumir validade por tecnologia ou duas testemunhas em qualquer contexto.

8. ENTREGA. Apresente matriz de riscos e decisões negociais pendentes, fundamentos com fonte/data, minuta coerente e checklist de documentos/autorização. Não invente lacunas essenciais nem entregue como pronto para assinatura quando faltam decisão, norma, autorização ou capacidade. Checklist: cadeia de direitos, publicidade identificada/veraz, escopo de imagem, condições reais de trabalho, remuneração confirmada, rescisão e sobrevivência, dados, menores/regulação e poderes. Diferencie revisão editorial de validação do caso e da operação concreta.
```

## Dicas

- Preço e acréscimo por uso de imagem são negociados; não há tabela universal baseada em 500 mil seguidores ou adicional de 30–50%.
- Identifique direitos de terceiros e coautores antes de conceder licença ou cessão; presença no vídeo não prova autoria integral.
- Defina entregas, aceite, exclusividade e pós-rescisão conforme negociação, sem impor silêncio como aprovação ou cláusula reputacional automática.
- Publicidade identificada não dispensa veracidade, prova das alegações e regras de produtos restritos ou menores.
- Examine dados pessoais e condições reais de trabalho; cláusulas contratuais não garantem conformidade nem afastam vínculo por si mesmas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 13 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
