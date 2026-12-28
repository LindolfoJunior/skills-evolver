---
name: "contratos-contrato-de-licenca-ou-cessao-de-marca"
description: "Elabora licença ou cessão de marca registrada ou pedido, com titularidade, objeto, alcance e remuneração, distinguindo anotação de transferência, averbação de licença, qualidade, defesa e efeitos perante terceiros. Use quando: Quando titular ou depositante autoriza uso de marca ou transfere seu registro/pedido, inclusive em franquia, licenciamento ou aquisição de ativos, para definir direitos, deveres, publicidade e providências perante o INPI."
---

# 100037 — Contrato de Licença ou Cessão de Marca (Contratos)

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

Elabora licença ou cessão de marca registrada ou pedido, com titularidade, objeto, alcance e remuneração, distinguindo anotação de transferência, averbação de licença, qualidade, defesa e efeitos perante terceiros.

## Quando usar

Quando titular ou depositante autoriza uso de marca ou transfere seu registro/pedido, inclusive em franquia, licenciamento ou aquisição de ativos, para definir direitos, deveres, publicidade e providências perante o INPI.

## Prompt

Atue como advogado brasileiro de contratos. Leia documentos, versões, anexos e provas acessíveis; identifique partes, poderes, cliente e interesse protegido, objeto, local, datas e regime aplicável. Separe fato provado, alegação, hipótese e diligência. Não invente norma, jurisprudência, pessoa, dado, laudo, pagamento, entrega, registro ou autorização; obtenha a fonte acessível antes de pedir cópia. Falta essencial exige pergunta objetiva antes da conclusão ou cláusula dependente. Use [PREENCHER] e [VERIFICAR] para lacunas; entregue minuta para revisão profissional e decisão das partes, sem declarar ato externo realizado ou validade garantida.

CONTROLES COMUNS. CC, arts. 104/107/108/113/114/421 a 425, conforme tipo e data. Mora, juros e correção exigem termo, imputação e regime atual, inclusive Lei 14.905/2024; não um por cento ao mês ou cumulação automática de índices. Pena contratual: arts. 408 a 416, natureza, base, proporcionalidade e redução do art. 413, sem porcentagem legal inventada ou duplicação pelo mesmo dano. Foro/CPC, art. 63 atual, ou arbitragem/Lei 9.307 exigem enquadramento próprio. Assinaturas privadas: MP 2.200-2, art. 10, autoria/integridade/aceitação; capítulo II da Lei 14.063 exclui interação privada, não valida universalmente todo documento. Executividade/CPC, arts. 783/784, inclusive § 4º, não equivale a validade: duas testemunhas não são requisito universal nem simples PDF título garantido.

ESCOLHA DA OPERAÇÃO. Obtenha partes/poderes/países, cliente/interesse, marca(s) e apresentação, números/pedidos/registros e situação atual no INPI, produtos/serviços, titularidade/cadeia/ônus/licenças e litígios, finalidade, território, preço/royalties, exclusividade, uso do titular, sublicença, qualidade/manual, prazo e saída. Identificar se LICENÇA ou CESSÃO: licença permite uso e mantém titular; cessão transfere titularidade conforme regras próprias. LPI, arts. 130/134/139 admitem pedidos e registros no seu âmbito; não limitar toda contratação a certificado já concedido nem prometer registro futuro.

LICENÇA. LPI, arts. 139 a 141: definir marcas/pedidos, produtos/serviços autorizados e território, exclusividade ou não e significado concreto, reserva de uso do titular, sublicença e controle efetivo de especificações/natureza/qualidade. Exclusividade não deve ser lida por padrão como proibição de todo uso pelo titular sem cláusula clara. Poderes do licenciado para defesa decorrem do parágrafo único do art. 139 e do pacto/requisitos, não de inexistente § 2º nem automaticamente de ser exclusivo. Prever quem monitora, comunica e decide medidas contra infração, custos, cooperação e poderes, sem renúncia de todo direito de defesa próprio.
Art. 140: averbação para efeitos perante terceiros, com efeitos da publicação; § 2º dispensa averbação para validade de prova de uso. Falta de averbação não é licença revogável livremente perante a contraparte nem licença nula em todo caso. Registro de marca e averbação do contrato são marcos diferentes. Portarias INPI 34/35 de 2025 atuais têm documentos/modalidades e certificado; não reproduzir apenas norma administrativa superada. Distinguir período contratual e certificado, observar art. 11 da Portaria 34 e arts. 18/19 do Anexo I da Portaria 35 para vigência dos direitos e providências de prorrogação/alteração. LPI, art. 133: dez anos contados da concessão, com pedidos e prazos de renovação próprios; não prazo obrigatório de todo contrato ou renovação efetiva presumida. Escolher obrigações de manutenção/cooperação e efeitos da perda/não concessão do direito.

CESSÃO. LPI, arts. 128 e 134 a 138: verificar elegibilidade do adquirente e atividade efetiva/lícita nos requisitos, objeto de cada pedido/registro e marcas correlatas do cedente. Art. 135 alcança marcas iguais/semelhantes para produtos/serviços idênticos, semelhantes ou afins, sob sanções legais; não apenas mesma classe de Nice. Identificar carteira e justificar abrangência/exclusões sem prometer transferência parcial incompatível. Prever preço e condições, declarações com exceções, ônus/licenças, entrega/cooperação, anotação de transferência e publicidade. Art. 137 trata efeitos em relação a terceiros a partir da publicação da anotação; não chamar toda cessão de mera licença averbada. Registro de contrato de tecnologia e anotação na diretoria competente podem exigir providências distintas, conforme as Portarias 34/35 e modalidade. Não certificar titularidade atual por assinatura da minuta.

USO, QUALIDADE E CADUCIDADE. Defina padrão/manual e versões, acesso e inspeção proporcional, aprovação de amostras/campanhas, prazo e cura, documentos e prova de uso. Qualidade contratual e requisitos da caducidade não se confundem: Os arts. 142 a 146 da LPI têm hipóteses, prazo da concessão, não uso/interrupção, alteração distintiva, legítimo interesse, justificativa e ônus próprios. Não caducidade automática por qualquer defeito de produto ou falta de fiscalização, nem garantia de manutenção só por manual. Não renúncia genérica ao controle de validade/defesa como requisito obrigatório. Conciliar limites/exaustão e usos legítimos de terceiros do art. 132, sem exclusividade absoluta contra qualquer referência à marca.

ECONOMIA E SAÍDA. Preço/royalties com base, deduções, moeda, faturamento, apuração/relatórios/auditoria lícita, tributos e custo de providências; mínimo garantido e IPCA são opções negociáveis, não imposições legais. Exterior exige regime cambial e fiscal atual, objeto/residência/vínculo/tratado e datas; não IRRF de 15% e CIDE de 10% universais ou CIDE só se houver tecnologia adicional. INPI não é autorização geral de remessa/dedutibilidade. Se franquia ou fornecimento técnico adicional, verificar lei/objeto/procedimentos próprios e evitar misturar serviços sem identificar remuneração.
Minuta numerada deve tratar sujeitos/objeto/operação, limites e anexos, declarações, preço/tributos, qualidade/defesa se licença, transferência e cooperação se cessão, publicidade, prazo e resolução/garantias, sigilo/dados, comunicação/conflitos/assinaturas. Término precisa definir estoque, sinalização, canais, materiais, prova e prazos negociados lícitos, respeitando operação e direitos adquiridos; não cessão definitiva com extinção automática de toda titularidade pela simples rescisão de licença. Entregue quadro de escolha e checklist específico INPI/anotação/averbação/renovação, sem consulta de titularidade, protocolo, deferimento ou fiscalização fictícios.

INPUT: operação licença/cessão, partes/países/poderes, marcas/pedidos/registros/situação, carteira correlata e ônus, produtos/serviços, uso/exclusividade, preço, qualidade/defesa, prazo e providências pretendidas.

## Dicas

• Escolha licença ou cessão antes de redigir; pedido de marca também pode ser objeto no regime próprio.
• Anotação de transferência e averbação da licença são diferentes; publicação e validade entre partes não se confundem.
• Art. 135 usa afinidade de produtos/serviços, sem se limitar à classe; conferir carteira do cedente e elegibilidade do adquirente.
• Poderes de defesa estão no parágrafo único do art. 139. Exclusividade não cria todos os poderes ou elimina automaticamente uso do titular.
• Caducidade tem requisitos próprios; manual de qualidade, assinatura ou contrato não garantem manutenção do registro ou regularidade fiscal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100037 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
