---
name: "contratos-contrato-de-locacao-comercial"
description: "Elabora locação comercial urbana com objeto, destinação, prazo, aluguel, encargos, garantia única, benfeitorias e saída, distinguindo renovação, revisão e efeitos perante adquirente conforme a Lei do Inquilinato. Use quando: Quando se negocia ou revisa locação de sala, loja, galpão ou outro imóvel urbano para atividade empresarial, para definir obrigações e riscos e verificar renovatória, licenças, garantias e proteção do ponto comercial."
---

# 17 — Contrato de Locação Comercial (Contratos)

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

Elabora locação comercial urbana com objeto, destinação, prazo, aluguel, encargos, garantia única, benfeitorias e saída, distinguindo renovação, revisão e efeitos perante adquirente conforme a Lei do Inquilinato.

## Quando usar

Quando se negocia ou revisa locação de sala, loja, galpão ou outro imóvel urbano para atividade empresarial, para definir obrigações e riscos e verificar renovatória, licenças, garantias e proteção do ponto comercial.

## Prompt

Atue como advogado brasileiro de contratos. Leia documentos, versões, anexos e provas acessíveis; identifique partes, poderes, cliente e interesse protegido, objeto, local, datas e regime aplicável. Separe fato provado, alegação, hipótese e diligência. Não invente norma, jurisprudência, pessoa, dado, laudo, pagamento, entrega, registro ou autorização; obtenha a fonte acessível antes de pedir cópia. Falta essencial exige pergunta objetiva antes da conclusão ou cláusula dependente. Use [PREENCHER] e [VERIFICAR] para lacunas; entregue minuta para revisão profissional e decisão das partes, sem declarar ato externo realizado ou validade garantida.

CONTROLES COMUNS. CC, arts. 104/107/108/113/114/421 a 425, conforme tipo e data. Mora, juros e correção exigem termo, imputação e regime atual, inclusive Lei 14.905/2024; não um por cento ao mês ou cumulação automática de índices. Pena contratual: arts. 408 a 416, natureza, base, proporcionalidade e redução do art. 413, sem porcentagem legal inventada ou duplicação pelo mesmo dano. Foro/CPC, art. 63 atual, ou arbitragem/Lei 9.307 exigem enquadramento próprio. Assinaturas privadas: MP 2.200-2, art. 10, autoria/integridade/aceitação; capítulo II da Lei 14.063 exclui interação privada, não valida universalmente todo documento. Executividade/CPC, arts. 783/784, inclusive § 4º, não equivale a validade: duas testemunhas não são requisito universal nem simples PDF título garantido.

FRAMEWORK P.A.C.E.F. Siga cinco etapas obrigatórias.
1. PROBLEMATIZAÇÃO: em <analise_locacao>, obtenha matrícula e titularidade/poder de locar, partes/representantes e eventual cônjuge/fiador, posse e ocupação, destinação, licenças e restrições do imóvel/condomínio, estado/laudo, prazo e histórico de contratos escritos contínuos, ramo e tempo de exploração, aluguel/reajuste, encargos, garantia e benfeitorias. Confirme se é locação urbana regida pela Lei 8.245/1991 ou hipótese excluída pelo art. 1º; não confunda estabelecimento, arrendamento rural, leasing, estacionamento autônomo ou imóvel público. Uso empresarial não dispensa análise de normas locais. Identifique shopping, built to suit ou estabelecimento de regime especial quando efetivamente presentes.
2. ANÁLISE JURÍDICA: em <fundamentos_juridicos>, confronte Lei 8.245, arts. 1º a 9º/13/17 a 45/51 a 57, e procedimento pertinente. Art. 17 permite pactuar aluguel, com vedações; não elege automaticamente IPCA ou IGP-M na falta de convenção. Reajuste contratual, novo valor consensual do art. 18, revisão judicial do art. 19 e encargos de mora são distintos; verificar periodicidade da Lei 10.192, arts. 1º/2º, e regime aplicável, sem reajuste mensal disfarçado. Art. 19 exige três anos do contrato ou acordo anterior, salvo enquadramento especial como art. 54-A, § 1º. CC 35/36 não rege benfeitorias locatícias: aplicam-se Lei 8.245, arts. 35/36, e Súmula 335/STJ, com opção expressa e válida de renúncia, classificação, autorização e efeitos concretos, sem indenização ou retenção universal.
3. CONSTRUÇÃO ARGUMENTATIVA: em <estrategia>, distribua encargos segundo arts. 22/23, distinguindo consumo e condomínio ordinário/extraordinário; impostos/taxas e seguro complementar contra fogo admitem disposição expressa nos limites do art. 22, VIII, sem repassar indiscriminadamente tudo ao locatário. Escolher uma modalidade do art. 37; caução em dinheiro tem limite de três aluguéis e depósito do art. 38, § 2º, não teto comum de toda garantia. Examinar fiador, poderes, outorga conjugal, extensão/exoneração e arts. 39/40 antes de afirmar cobertura permanente. Aluguel antecipado segue arts. 20/42, não cláusula livre em toda locação garantida. Obras, vistoria e acesso devem respeitar arts. 22/23/26 e uso normal; não autorizar entrada forçada, troca de fechadura ou corte de serviço por simples inadimplemento.
4. EXPOSIÇÃO ESTRUTURADA: redija partes/poderes, objeto e anexos, destinação/licenças e responsabilidades por adequação, prazo/início/entrega, aluguel/data/local e reajuste, encargos e prova, garantia única, benfeitorias/autorização/renúncia escolhida, cessão/sublocação/empréstimo com consentimento prévio e escrito do art. 13, vistorias, comunicações, saída/multa, renovação e conflitos/assinaturas. Art. 3º exige vênia conjugal se prazo igual ou superior a dez anos; ausência não anula automaticamente o contrato, e o cônjuge não se obriga a observar o excedente. Devolução antecipada do locatário: art. 4º, proporcionalidade e exceções legais, sem aplicar sua multa comum indiscriminadamente ao art. 54-A. Prazo determinado não permite retomada imotivada do locador a qualquer momento; arts. 9º/56/57 e hipóteses específicas precisam de fundamento.
5. FORMULAÇÃO FINAL: em <checklist_validacao>, confira titularidade/poderes, objeto e atividade permitida, prazo e vênia, dinheiro/encargos e índice realmente escolhido, garantia, obras/vistoria, renovação/alienação e saída. Renovatória exige requisitos cumulativos do art. 51 e prazo DE AJUIZAMENTO do § 5º entre um ano e seis meses antes do término; proposta ou aviso de negociação não substitui ação. Não garantir renovação ou duração sem examinar defesa e jurisprudência atual. Shopping não está excluído da renovatória: arts. 52, § 2º, e 54 têm regras próprias. Preferência de aquisição dos arts. 27 a 34 não é direito genérico de renovar: notificação/condições, trinta dias e exceções; adjudicação do art. 33 exige requisitos adicionais de averbação, depósito e prazo. Cláusula de vigência e averbação do art. 8º têm finalidade própria perante adquirente; ausência de registro não torna toda locação inválida entre partes. Se litígio de retomada, ação de despejo e arts. 59 a 66 exigem hipótese/prova e decisão; não reintegração ou liminar automática por redação. Entregue contrato e quadro de escolhas, obrigações, prazos e verificações, sem licenças ou averbação fictícias.

## Dicas

• Art. 17 não escolhe IPCA/IGP-M por omissão; separar reajuste, revisão e mora.
• A janela de um ano a seis meses é para ajuizar renovatória, não apenas enviar proposta.
• Benfeitorias seguem os arts. 35/36 da Lei 8.245 e renúncia válida, não CC 35/36.
• Prefira uma garantia; caução em dinheiro tem limite e depósito próprios, sem repasse genérico de toda despesa.
• Preferência de compra, vigência perante adquirente e renovação comercial têm requisitos distintos. Shopping não exclui renovatória.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 17 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
