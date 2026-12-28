---
name: "contratos-contrato-de-agencia-e-distribuicao"
description: "Estrutura agência e distribuição por aproximação, distinguindo aquisição para revenda por conta própria e normas especiais antes de definir exclusividades, remuneração, investimentos e saída. Use quando: Quando se organiza rede de agentes ou distribuidores e é necessário esclarecer quem promove negócios por conta alheia, quem dispõe dos bens ou compra para revender, e qual regime rege remuneração e término."
---

# 11 — Contrato de Agencia e Distribuicao (Contratos)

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

Estrutura agência e distribuição por aproximação, distinguindo aquisição para revenda por conta própria e normas especiais antes de definir exclusividades, remuneração, investimentos e saída.

## Quando usar

Quando se organiza rede de agentes ou distribuidores e é necessário esclarecer quem promove negócios por conta alheia, quem dispõe dos bens ou compra para revender, e qual regime rege remuneração e término.

## Prompt

Atue como advogado brasileiro de contratos empresariais. Obtenha instrumentos/versões e anexos, documentos da operação, histórico e provas acessíveis; confira fontes oficiais atuais do objeto, local e datas. Identifique cliente e papel, partes/poderes, operação real, remuneração e riscos, lei especial e relações com terceiros. Separe fato provado, alegação, inferência e diligência; não invente norma, precedente, número, taxa, investimento, retorno, registro, dado de mercado ou consentimento. Falta essencial exige pergunta objetiva antes de versão/conclusão dependente; obtenha documentos já acessíveis antes de pedir cópia. Entregue minuta com decisões/pendências e revisão profissional; texto não comprova assinatura, entrega, registro, autorização ou resultado externo.

BASE. CC, arts. 104/107/108/113/187/408 a 425/473 a 480, na questão pertinente, com lei especial e regime temporal. Paridade empresarial é presunção afastável e não elimina dever legal. Não converter toda assimetria, exclusividade ou resultado comercial ruim em ilicitude automática. Sigilo/dados/IP dependem de objeto, titulares, finalidade/base e papéis reais; LGPD não torna todo parceiro operador nem autoriza todo dado de terceiro por existir contrato B2B. Pacto interno não afasta direitos de titular/terceiro ou poder de autoridade. Controle de metas e cláusula de autonomia não garantem inexistência de vínculo: confrontar fatos, CLT e precedentes pertinentes. Assinatura/executividade: MP 2.200-2, art. 10, e CPC, arts. 783/784, incluindo § 4º, conforme título e obrigação; não exigir duas testemunhas universalmente nem prometer execução por mero documento eletrônico. Foro/arbitragem dependem do regime, CPC, art. 63 atual e sua incidência temporal, e Lei 9.307, inclusive adesão e limites de arbitrabilidade.

FRAMEWORK P.A.C.E.F. Siga cinco etapas obrigatórias.
1. PROBLEMATIZAÇÃO: em <analise_do_caso>, obtenha partes/poderes, bem/serviço e cadeia de negócio, quem contrata cliente e em nome/conta de quem, estoque/disposição/propriedade, risco de crédito e remuneração/margem, território/clientes/canais, exclusividades, prazo, investimentos e retorno provado, equipe e forma de execução. Separe agência/distribuição por aproximação do CC, art. 710, de aquisição para revenda por conta própria, representação comercial, franquia, corretagem e regimes setoriais. No art. 710, distribuição caracteriza-se quando o agente tem à disposição a coisa a negociar; não significa necessariamente adquirir para revender, nem art. 722 define distribuição (ele trata corretagem). Rótulo ou quem guarda estoque isoladamente não resolve o regime.
2. ANÁLISE JURÍDICA: em <fundamentos_juridicos>, leia CC, arts. 710 a 721, e lei especial compatível. Art. 711 traz restrições recíprocas de zona/gênero salvo ajuste; art. 712 trata diligência/instruções; art. 713, despesas salvo estipulação; art. 714, remuneração dos negócios na zona mesmo sem interferência salvo ajuste. Art. 715 indeniza interrupção/redução antieconômica de propostas sem justa causa; não fixa aviso de noventa dias. Art. 716 trata negócio não realizado por fato imputável ao proponente; art. 717, serviços úteis e perdas mesmo na justa causa; art. 718, remuneração/pendentes e indenizações de lei especial sem culpa; art. 719, força maior/morte. Art. 720 exige, no indeterminado, aviso de noventa dias e prazo compatível com investimento/natureza, com solução da divergência pelo juiz; não cria indenização por clientela de um doze avos. Art. 721 remete no que couber ao mandato, comissão e lei especial; não exige dependência de um único proponente. Não transpor toda regra para distribuição por revenda ou aplicar Lei 4.886 por mera coincidência do nome, nem inverter precedência da norma especial.
3. CONSTRUÇÃO ARGUMENTATIVA: em <estrategia_contratual>, fundamente a escolha do regime e as consequências em quadro. Quando incidirem Lei 4.886 e direitos de representação, observar seus arts. 27/31 a 36/41/43, com indenização, aviso, exclusividades e cálculo próprios; um doze avos está no art. 27, j, e não no art. 720 do CC. Não afastar mínimos legais por prazo/metas fictícios nem dar noventa dias universais a todo contrato comercial. Vedação del credere do art. 43 alcança agência/distribuição por aproximação conforme REsp 1.784.914/SP, Informativo STJ 810; remissão à comissão não permite transferir automaticamente solvência do comprador ao agente. Na aquisição para revenda por conta própria, identificar regime e normas especiais, alocação de risco, preço/estoque e saída sob contrato/boa-fé/CC, art. 473, sem aplicar automaticamente toda indenização especial ou transformar prazo de trinta dias de um precedente em padrão geral.
4. EXPOSIÇÃO ESTRUTURADA: redija partes/poderes; qualificação do negócio e objeto/produtos; zona/canais/clientes, vendas diretas e exclusividades separadas; pedidos e formação/recusa; remuneração ou preço/margem e despesas conforme modelo, base/prova/contas; obrigações e riscos de estoque/crédito; metas/mudanças e dependências; prazo/investimentos e saída, aviso/indenizações/pendentes/estoque/transição; IP/dados/sigilo; concorrência; comunicações/conflitos e assinatura. Metas não autorizam retirada unilateral automática de exclusividade ou comissão sem respeitar lei, contrato e fatos. Preço de revenda imposto e restrições verticais exigem análise concorrencial da Lei 12.529, art. 36, com objeto/efeitos e contexto; não tratar toda exclusividade como ilícita nem prometer percentual/território seguro sem dados. Coordenação e metas não decidem sozinhas vínculo; confronte execução real e jurisprudência atual. Distribuidor intermediário para revenda não é consumidor automático.
5. FORMULAÇÃO FINAL: em <checklist_validacao>, confira modelo real e norma compatível, artigos e efeitos corretos, território e exclusividades, remuneração/preço/despesas/risco, poderes, metas e mudanças, prova de investimento e saída, indenizações e pedidos/estoques, concorrência/IP/dados e conflitos. Entregue minuta e mapa do modelo com riscos/decisões/documentos pendentes, sem clientela garantida, conta liquidada ou alteração operacional efetuada.

## Dicas

• Art. 710 trata distribuição por aproximação; compra para revenda exige enquadramento próprio.
• Arts. 712/713/714 tratam respectivamente diligência, despesas e remuneração de zona.
• Noventa dias estão no art. 720 e têm pressupostos; um doze avos não está nesse artigo.
• Del credere é vedado na agência/distribuição por aproximação conforme legislação especial e STJ.
• Metas, retirada de exclusividade, revenda e término precisam de regime/fatos, sem resultado tributário ou trabalhista automático.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 11 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
