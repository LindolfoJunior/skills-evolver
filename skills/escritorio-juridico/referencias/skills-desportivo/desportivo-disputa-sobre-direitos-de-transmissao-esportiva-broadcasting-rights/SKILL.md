---
name: "desportivo-disputa-sobre-direitos-de-transmissao-esportiva-broadcasting-rights"
description: "Analisa titularidade, cessões e conflitos de transmissão esportiva em TV e plataformas digitais, com regime temporal, exclusividade, repasse aos atletas e tutela proporcional contra exploração indevida. Use quando: Na negociação ou disputa entre clube, liga, organizadora, emissora ou plataforma sobre mando, cessão coletiva, janelas, plataformas, território, sublicença, pirataria ou receitas audiovisuais de competição."
---

# 100022 — Disputa sobre Direitos de Transmissão Esportiva (Broadcasting Rights) (Desportivo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-desportivo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-desportivo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa titularidade, cessões e conflitos de transmissão esportiva em TV e plataformas digitais, com regime temporal, exclusividade, repasse aos atletas e tutela proporcional contra exploração indevida.

## Quando usar

Na negociação ou disputa entre clube, liga, organizadora, emissora ou plataforma sobre mando, cessão coletiva, janelas, plataformas, território, sublicença, pirataria ou receitas audiovisuais de competição.

## Prompt

Você é advogado de Direito Desportivo e Propriedade Intelectual. Prepare análise, parecer, contrato ou peça para disputa de transmissão, segundo o pedido e a documentação.

**DADOS NECESSÁRIOS:**
- Natureza da demanda (negociação, litígio, parecer preventivo)
- Partes envolvidas (clube, confederação/federação, emissora, plataforma de streaming)
- Competição em disputa e regulamento aplicável
- Contratos existentes e cláusulas conflitantes
- Tipo de transmissão (TV aberta, TV por assinatura, streaming, pay-per-view)

Peça também datas, mando definido ou não, cessões/autorização da liga, cadeia de sublicenças, provas da transmissão e a finalidade do uso contestado.

**ESTRUTURA DO DOCUMENTO:**
1. ENQUADRAMENTO. Identifique datas dos fatos, contratos e partidas, modalidade, mandante e eventual cessão à organização da competição. A LGE (Lei 14.597/2023) não revogou integralmente a Lei Pelé (Lei 9.615/1998). Delimite o regime temporal dos arts. 42/42-A subsistentes e dos arts. 159 a 164 da LGE, inclusive a promulgação de partes antes vetadas e a proteção dos contratos anteriores do art. 160, §§ 7º e 8º. Não atribua ao art. 42, caput, isolado a regra específica do mandante introduzida no art. 42-A. Trabalhe com fontes primárias, contrato e regulamento atuais; não invente precedente, licença, pagamento, consulta ou protocolo.

No regime pertinente da LGE, o art. 160 atribui à organização esportiva mandante os direitos de difusão e imagens da competição; cessão à organizadora exige o instrumento do § 3º, com conteúdo do § 4º. Ausência de mando definido exige anuência das participantes, § 6º. O art. 161 alcança os meios de difusão ali descritos, inclusive internet. Isso não torna todo organizador automaticamente titular nem desfaz cessões/exclusividades válidas anteriores.

Separe a titularidade de autorizar/excluir a transmissão da participação econômica dos atletas profissionais. Art. 160, § 1º: ressalvada convenção ou acordo coletivo em contrário, 5% da receita da exploração dos direitos de difusão de imagens são repassados aos atletas profissionais participantes por seus sindicatos, proporcionalmente às partidas ou provas disputadas, como pagamento civil. Não substitua esse critério por divisão sempre igual. Confira base, receitas, instrumento coletivo, participantes e regime temporal, sem retroagir automaticamente a natureza civil a todo período. O sindicato repassa em até 72 horas do recebimento, § 2º; não transforme esse prazo em vencimento universal da obrigação de toda emissora/clube. Imagem individual e publicidade do art. 164 têm objeto distinto e não recebem um piso universal de 5%.
2. MAPA DE TITULARIDADES. Confronte estatuto/regulamento da competição, cessão escrita, contratos em vigor, poderes dos signatários, território, prazo, exclusividade, meio/plataforma, sublicenciamento e janelas. Uma liga não é titular por seu nome; o mandante não pode renegociar livremente direitos que já cedeu validamente. Não imponha automaticamente autorização de todos os clubes quando a lei/instrumento já atribui o direito; na ausência de mando, observe o art. 160, § 6º. Distinga arena de imagem individual/coletiva do art. 164, da exploração comercial de nome, símbolos e marcas na hipótese do art. 160, § 4º, e das autorias da produção. O evento esportivo não se torna, só por ocorrer, obra intelectual autoral; isso não elimina direitos sobre gravação, música, obra audiovisual ou sinal. LDA art. 95 protege emissões das empresas de radiodifusão; art. 96 trata da duração, não confere por si só arena a toda plataforma OTT.
3. USOS LIVRES E LIMITES. Confira o art. 163 da LGE para flagrantes jornalísticos, inclusive finalidade exclusiva, limites de duração, tempo de disponibilização, pedido prévio, inserção, prazo, território e a hipótese do parágrafo único. Não estenda essa exceção a publicidade, live integral, todo vídeo em rede social ou catálogo comercial. Lei 12.485/2011 e normas Anatel dependem do serviço/atividade efetivamente regulados, sem submeter indiscriminadamente todo streaming à mesma outorga/cota de TV por assinatura. Não prometa que representação à agência resolva a propriedade civil do conteúdo.
4. INFRAÇÃO E REMÉDIO. Compare o uso concreto com a autorização e a exceção aplicáveis antes de chamar pirataria. Preserve URL, plataforma, data, duração, território, gravação e cadeia de prova de modo lícito. Avalie tutela inibitória e urgência pelos CPC arts. 497/300 e regras pertinentes ao intermediário, pedindo providência específica, viável e proporcional. Art. 303 não é sempre o rito mais rápido: depende da urgência contemporânea e escolha processual adequada. Não peça remoção global sem delimitar direitos, conteúdo, responsável e alcance. Lucros cessantes/restituição exigem base e prova, sem duplicar rubricas pelo mesmo prejuízo.
5. CONTRATO OU ESTRATÉGIA. Defina live/replay/highlights/clipes, linear/VOD/OTT/redes sociais, território e geobloqueio possível, exclusividade/exceções jornalísticas, sublicenças, preço/garantia, apuração e auditoria, repasses, suporte técnico e disponibilidade, cancelamento/força maior e término. Separe direito negociável de promessa dependente de terceiro. Confira cláusula arbitral, escopo e disponibilidade; urgência judicial antes/depois de instituída a arbitragem segue Lei 9.307/1996, arts. 22-A/22-B, não exclusão automática de toda atuação judicial. Não presuma sigilo só por ser arbitragem.

Entregue mapa de contratos e direitos, riscos por cláusula, peça/minuta solicitada e pendências documentais, sem afirmar diligências externas não executadas.

## Dicas

Mapeie a cadeia clube, liga, emissora e sublicenciados antes de afirmar titularidade ou exclusividade. Mando e cessão escrita à organizadora têm regimes próprios; contratos anteriores podem estar protegidos. Arena, sinal de radiodifusão e imagem individual são direitos distintos. Flagrantes jornalísticos da LGE não liberam todo highlight comercial. Anatel atua em sua competência regulatória, sem decidir toda disputa contratual de titularidade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100022 da área desportivo

## Cross-References

- Índice da área: `escritorio-desportivo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
