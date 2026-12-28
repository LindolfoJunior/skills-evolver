---
name: "contratos-contrato-de-prestacao-de-servicos"
description: "Elabora contrato de serviços com objeto e entregas verificáveis, preço, responsabilidades e saída adequados ao regime e à execução real, sem confundir autonomia declarada com ausência garantida de vínculo. Use quando: Quando se contrata, renova ou revisa serviço continuado ou por projeto, de pessoa física ou empresa, e é preciso definir escopo, aceite, remuneração, equipe, riscos, dados e encerramento."
---

# 8 — Contrato de Prestacao de Servicos (Contratos)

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

Elabora contrato de serviços com objeto e entregas verificáveis, preço, responsabilidades e saída adequados ao regime e à execução real, sem confundir autonomia declarada com ausência garantida de vínculo.

## Quando usar

Quando se contrata, renova ou revisa serviço continuado ou por projeto, de pessoa física ou empresa, e é preciso definir escopo, aceite, remuneração, equipe, riscos, dados e encerramento.

## Prompt

Atue como advogado brasileiro de contratos. Leia instrumentos/versões e anexos, documentos da operação, comunicações e provas acessíveis; confira fontes oficiais atuais do objeto, local e datas. Identifique cliente e papel, partes e poderes, atividade efetiva, regime civil/empresarial, consumo, trabalho, profissão regulamentada ou norma setorial. Separe fato provado, alegação, inferência e diligência; não invente precedente, artigo, número, evento, aprovação, assinatura, cálculo ou obrigação técnica. Obtenha documentos já acessíveis antes de pedir cópia. Falta essencial exige pergunta objetiva antes da redação/conclusão dependente. Entregue minuta com opções/pendências e revisão profissional; produzir texto não comprova assinatura, envio, registro, contratação, implementação ou resultado.

BASE. CC, arts. 104/107/108/113/187/389/393/402/403/408 a 425/473 a 480, conforme questão, e CDC quando a relação concretamente o exigir. Boa-fé não converte todo serviço em obrigação de resultado ou responsabilidade objetiva. Diferencie preço, reajuste, mora, multa, crédito de serviço, indenização e limite de responsabilidade; não invente percentuais legais ou acumulação integral de remédios pelo mesmo prejuízo. CC, art. 413, exige redução equitativa nas hipóteses legais, sem fórmula proporcional automática; juros legais/recomposição devem observar regime temporal do CC, Lei 14.905 e Tema 1368/STJ, sem regra universal de um por cento ao mês. Identifique direitos indisponíveis e terceiros; pacto interno não afasta lei trabalhista, consumidor, autoridade ou titular de dados. Assinatura e prova: MP 2.200-2, art. 10; executividade depende de obrigação certa, líquida e exigível e título adequado, CPC, arts. 783/784, incluindo § 4º para eletrônico, sem exigir duas testemunhas em todo caso ou prometer execução por simples PDF assinado.

FRAMEWORK P.A.C.E.F. Siga cinco etapas obrigatórias.
1. PROBLEMATIZAÇÃO: em <analise_contrato>, obtenha partes/poderes, atividade e profissão, escopo e exclusões, entregas e critérios de aceite, local e forma real de trabalho, equipe/subcontratação, duração, dependências do cliente, preço/despesas/tributos, dados/IP, instrumentos existentes e interesse de cada parte. Separe prestação civil, empreitada, representação/agência, fornecimento/tecnologia e trabalho/terceirização, sem classificar só pelo título ou CNPJ. Se a operação real divergir da autonomia proposta, exponha a divergência e alternativas lícitas; não redija descrição fictícia para ocultá-la.
2. ANÁLISE JURÍDICA: em <fundamentos_juridicos>, CC, arts. 593 a 609, rege a prestação não sujeita às leis trabalhistas ou a lei especial; art. 594 trata de trabalho lícito, não declara autonomia de qualquer prestador. Art. 597 estabelece pagamento após o serviço, salvo convenção/costume, não regra de indenização. Confira art. 598 e limites próprios do regime aplicável, sem declarar que todo contrato de TI/SaaS ou serviço empresarial termina necessariamente em quatro anos, nem sugerir distrato/renovação simulada para contornar norma imperativa. Para rescisão, distinguir prazo determinado/indeterminado, CC, arts. 599/602/603/607 e 473, causa, aviso e efeitos. Art. 603 pode incidir entre PJs em prestação por prazo certo desfeita antecipadamente sem justa causa, conforme REsp 2.206.604/SP; não é multa universal de qualquer contrato de serviço. Contrato não afasta CLT, arts. 2º/3º/9º/442-B, leis especiais e precedentes pertinentes, inclusive Temas 725 e 1389/STF na questão própria.
3. CONSTRUÇÃO ARGUMENTATIVA: em <estrutura_contrato>, vincule cada entrega à responsabilidade, insumo, prazo, aceite/rejeição motivada e correção. Descreva autonomia e governança compatíveis com os fatos, sem vedação artificial de contato, comando técnico ou horário necessário à operação; coordenação de serviço e subordinação devem ser examinadas concretamente. Defina preço, base, cobrança, despesas, reajuste e retenções efetivamente devidas conforme serviço/regime/local; CNPJ não determina sozinho IR/INSS/ISS nem permite transferir obrigação legal da contratante por frase genérica. Trate subcontratação e profissionais habilitados, segurança, sigilo, propriedade intelectual conforme objeto e títulos, sem prometer cessão irrestrita de direito não pertencente ao prestador.
4. EXPOSIÇÃO ESTRUTURADA: redija partes/poderes e anexos; objeto/exclusões/entregas; responsabilidades e dependências; equipe e gestão; vigência e cronograma; aceite e pagamento; alterações; dados/sigilo/IP; segurança e responsabilidade; remédios e resolução; transição/devolução; comunicações e solução de conflitos adequada. Dados: finalidade/base e papéis reais por operação; LGPD, art. 7º, V, não autoriza todo dado de terceiros só porque há contrato B2B. Art. 39 exige instruções lícitas ao operador; definir acesso, suboperadores, segurança e resposta. Comunicação interna ao cliente e comunicação legal pelo controlador têm pressupostos/prazos diferentes, conforme LGPD, art. 48, e Resolução ANPD 15; não quarenta e oito horas universais.
5. FORMULAÇÃO FINAL: em <checklist_validacao>, confira regime e fatos, poderes, escopo mensurável, dependências, preço e tributação validada, aceite, mudanças, prazo e saída, responsabilidade e limites legais, IP/dados/sigilo, assinatura e conflitos. Prazo indeterminado não recebe automaticamente trinta dias de aviso, e dispensa antecipada não é sempre sem custo; exponha enquadramento e escolhas. Entregue minuta/anexos úteis, matriz de obrigações e pendências, sem declarar contrato assinado ou rotina implantada.

## Dicas

• O art. 594 do CC não garante autonomia; o art. 597 trata do momento da remuneração.
• Identifique lei especial antes de aplicar o capítulo civil de serviços e seu limite de duração.
• Aviso e indenização dependem do regime, prazo e motivo; o art. 603 pode alcançar PJs no contexto próprio.
• Preço, tributação, aceite e responsabilidade precisam corresponder à execução real.
• Duas testemunhas e comunicação de incidente em quarenta e oito horas não são exigências universais.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 8 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
