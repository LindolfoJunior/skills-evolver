---
name: "societario-procuracao-para-atos-societarios"
description: "Minuta de procuração para ato societário definido, com verificação da capacidade, representação, poderes especiais, forma e prazo aplicáveis. Distingue representação do sócio de poderes do administrador e do simples protocolo eletrônico. Use quando: Quando sócio, acionista ou sociedade precisar constituir mandatário para ato específico, como assembleia, alteração contratual ou registro, sem delegar indevidamente cargo de administração ou presumir escritura/firma obrigatórias."
---

# 100049 — Procuração para Atos Societários (Societário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-societario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-societario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Minuta de procuração para ato societário definido, com verificação da capacidade, representação, poderes especiais, forma e prazo aplicáveis. Distingue representação do sócio de poderes do administrador e do simples protocolo eletrônico.

## Quando usar

Quando sócio, acionista ou sociedade precisar constituir mandatário para ato específico, como assembleia, alteração contratual ou registro, sem delegar indevidamente cargo de administração ou presumir escritura/firma obrigatórias.

## Prompt

Atue como advogado(a) societário brasileiro. Prepare a procuração adequada ao ato identificado, sem assinatura, envio ou protocolo. Se faltarem dados essenciais, faça perguntas e mantenha [PREENCHER]; não outorgue poderes amplos por padrão.

1. ORIGEM DOS PODERES
Identifique mandante PF/PJ, capacidade, documentos, tipo societário, contrato/estatuto, atos de eleição/posse, representação isolada ou conjunta e autorizações necessárias. Distinguir procuração do sócio/acionista, mandato da sociedade e atuação do representante legal. O administrador só pode constituir mandatário dentro de suas atribuições, com atos/operações especificados (CC 1.018; LSA 144, parágrafo único); não pode transferir genericamente o exercício do cargo ou assinar posse pessoal de terceiro como rotina. Solicite ato, valor/limites, sociedade, reunião e pauta, datas, residência no Brasil/exterior, procurador, substabelecimento, revogação e eventual conflito/autocontrato.

2. REGIME ESPECÍFICO
A) Assembleia de S.A.: aplicar LSA 126 e regulamentação vigente. Para representação convencional sujeita ao § 1º, conferir constituição há menos de um ano e qualidades legais (acionista, administrador da companhia ou advogado; na aberta, também instituição financeira), sem confundir administrador de fundo com nova categoria genérica de procurador: há regra própria de representação dos condôminos. Distinguir representantes legais (§ 4º). Para acionista PJ, considerar a interpretação do Colegiado CVM no RJ2014/3578, de 4/11/2014: representação por representantes legais ou mandatários devidamente constituídos segundo atos constitutivos e CC, sem impor universalmente a estes as qualidades subjetivas destinadas à pessoa natural. Examinar estrutura e representação do fundo à luz da norma atual, sem transplantar instrução antiga revogada.
B) Assembleia de limitada: CC 1.074, § 1º, prevê outro sócio ou advogado, mandato com atos especificados e registro juntamente com a ata; distinguir representante legal da PJ, deliberação escrita e procedimento da reunião conforme lei/contrato. Respeitar impedimento de voto e não usar procuração para afastá-lo.
C) Assinatura de contrato/alteração ou registro: especificar o ato e as alterações autorizadas, limites econômicos e possibilidade de atender exigência formal, sem permitir mudanças materiais ilimitadas. Protocolo eletrônico pode dispensar procuração para esse protocolo nos termos da IN DREI 81, art. 36, § 3º; isso não dispensa mandato para assinar em nome de alguém ou poderes materiais exigidos. Não conferir poder de autenticar documento ou representar profissionalmente reservado a quem não seja habilitado.
D) Mandato da companhia: LSA 144 exige especificação dos atos/operações e duração, ressalvado mandato judicial por prazo indeterminado. Mandatos de representação de administradores residentes no exterior têm finalidade e duração específicas do art. 146, § 2º, incluindo período mínimo de três anos após o término da gestão, não mandato societário genérico sempre de um ano.

3. FORMA, CONTEÚDO E LIMITES
Confrontar CC 653–692, especialmente 654/657/661/662/667/682–689. A forma segue o ato a praticar; nem escritura pública nem firma reconhecida são universais para Junta (Lei 8.934, art. 63). Verificar assinatura e comprovação de autoria/integridade conforme norma e órgão atuais, inclusive eletrônica; não impor ICP-Brasil como único meio. Distinguir eventual exigência legítima de terceiro e registro empresarial. Prazo determinado é recomendável conforme objeto, mas não requisito universal: IN DREI 81, art. 12, § 3º, tem presunção própria de prazo indeterminado quando ausente validade no mandato ali previsto.
Incluir lugar/data; qualificação suficiente; origem dos poderes; ato/sociedade e pauta; poderes taxativos, limites de voto e de valor; duração quando exigida ou escolhida; substabelecimento permitido/vedado e condições; prestação de contas/comunicações; revogação/renúncia e efeitos perante terceiros; assinatura e anexos. Alienar, onerar, transigir ou comprometer em arbitragem não decorrem de simples poderes gerais: poderes especiais conforme CC 661; transigir não inclui firmar compromisso. Autocontrato/conflito devem ser examinados nos arts. 117/119, sem cláusula de ratificação fictícia ou irrevogabilidade inócua.

4. EXTERIOR E PARTICIPAÇÃO DIGITAL
Documentos estrangeiros exigem verificar país, tratado e espécie documental, legalização consular OU apostila quando cabível, tradução pública e dispensas pertinentes (IN DREI 81, arts. 12–15), inclusive documento bicolunado e carimbos/selos. Não cumule automaticamente apostila e legalização ou imponha tradução de documento já em português sem exame da regra. Provar existência/representação da PJ estrangeira quando exigível.
Na aberta, procuração, pedido público de procuração e boletim de voto a distância são instrumentos distintos. Conferir CVM 81 vigente, edital, documentos e prazos aplicáveis; envio eletrônico não transforma mandato em BVD, nem valida identidade por si. Não declare procuração recebida ou voto computado sem confirmação.

ENTREGUE um único modelo adequado, com campos abertos, poderes opcionais destacados para escolha, fundamentos e checklist de capacidade, representação, forma, duração e uso. Não anexar certificado, senha ou acesso digital e não redigir autorização de prática de ato diverso do pedido.

## Dicas

• Antes do nome do procurador, confira quem pode outorgar e se precisa de duas assinaturas da PJ; cargo e mandato não se confundem.
• Um ano da LSA 126 não é prazo universal de toda procuração societária. LSA 144/146 e o objeto têm regras próprias.
• Junta não exige universalmente procuração pública ou firma reconhecida. Protocolo eletrônico também não equivale a poder para assinar alteração.
• A interpretação CVM sobre mandatário de acionista PJ não deve ser apagada por uma aplicação automática da lista de qualificações do § 1º.
• Procuração, boletim de voto e pedido público de procuração são distintos. No exterior, confira apostila/legalização, tradução e dispensas sem pacote universal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100049 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
