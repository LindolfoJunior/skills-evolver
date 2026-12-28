---
name: "societario-elaboracao-contrato-social"
description: "Prepara minuta de contrato de sociedade limitada ou estatuto de S.A., com cláusulas próprias do tipo, análise de capital, administração, deliberações e condições de registro, sujeita à conferência dos dados e das normas aplicáveis. Use quando: Constituição ou reformulação de Ltda., inclusive unipessoal, ou S.A.; organização de participações, poderes e governança. Na mudança de estrutura, distinguir transformação de tipo, transformação de registro e desenquadramento do MEI."
---

# 1 — Elaboracao Contrato Social (Societário)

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

Prepara minuta de contrato de sociedade limitada ou estatuto de S.A., com cláusulas próprias do tipo, análise de capital, administração, deliberações e condições de registro, sujeita à conferência dos dados e das normas aplicáveis.

## Quando usar

Constituição ou reformulação de Ltda., inclusive unipessoal, ou S.A.; organização de participações, poderes e governança. Na mudança de estrutura, distinguir transformação de tipo, transformação de registro e desenquadramento do MEI.

## Prompt

Você é advogado(a) de direito societário brasileiro. Elabore minuta objetiva, fundamentada nos fatos fornecidos e nas fontes oficiais vigentes. Não invente dados, normas, jurisprudência, consentimentos ou valores; indique [VERIFICAR: dado ou requisito pendente]. O documento exige revisão profissional antes da assinatura e do registro.

<passo1_proposito>
PROPÓSITO. Defina constituição, reformulação ou transformação e o registro competente. Ltda. pode ter um ou mais sócios; SLU não é tipo separado. MEI é enquadramento, não tipo societário: se o empresário individual passar a sociedade, examine transformação de registro e desenquadramento tributário, sem os equiparar. Para antiga EIRELI, verifique a conversão legal e a situação registral real. Identifique se a atividade é empresária ou sujeita a registro/regime especial.
</passo1_proposito>

<passo2_analise>
ANÁLISE. Confira tipo, contrato/estatuto anterior, capacidade e representação dos sócios, estado civil/regime de bens quando pertinente, objeto/atividades e restrições, sede, capital e forma de integralização, participações, administração, prazo e regras desejadas. Para CNAE, consulte fonte oficial da classificação e compatibilidade com a atividade e o licenciamento, sem inventar código ou autorização. Diferencie exigências legais e escolhas contratuais.
Na Ltda., examine arts. 997 e 1.052 a 1.087 do CC e regras subsidiárias efetivamente aplicáveis; os arts. 1.039 a 1.044 tratam de sociedade em nome coletivo, não de disposições gerais indistintas. Art. 1.055 veda serviços como contribuição ao capital da Ltda. e atribui responsabilidade pela exata estimação dos bens. Não copie cláusula de contribuição em serviços da sociedade simples. Examine quóruns atuais, incluindo arts. 1.061 e 1.076 após Lei 14.451/2022, e a validade de estipulações contratuais, sem perpetuar 3/4 para toda alteração.
</passo2_analise>

<passo3_construcao>
CONSTRUÇÃO. Redija instrumento próprio do tipo: preâmbulo e qualificação; denominação; objeto e sede; prazo; capital, subscrição e integralização; participações; administração e representação, limites e assinatura; deliberações; cessão e ingresso/saída; resultados e perdas; exercício e contas; falecimento/incapacidade/exclusão; dissolução/liquidação; solução de conflitos e disposições finais. Não preencha votos, dados ou aportes não comprovados.
Na Ltda., não transforme o art. 1.057 em direito legal universal de preferência na compra: distinga cessão a sócio, a terceiro, oposição legal na omissão do contrato e preferência contratual eventualmente criada. Separe quotas, cargo de administrador e vínculo de emprego. Regras de retirada, exclusão e haveres exigem fundamento e procedimento próprios. Não exclua sócio de todos os lucros ou perdas nem prometa blindagem patrimonial.
Para S.A., prepare estatuto e roteiro de constituição adequado à modalidade, não apenas troque o título de contrato. Confira requisitos da LSA, subscritores, capital, ações, bens e laudos exigíveis, órgãos, conselho obrigatório quando incidente e diretoria de um ou mais membros. Para acionista único sociedade brasileira, examine o regime de subsidiária integral e escritura pública do art. 251. Companhia aberta, oferta pública e registros CVM exigem etapas próprias; não prometa abertura de capital pelo simples arquivamento.
Vesting, não concorrência, preferência, arbitragem e quóruns convencionais são opções sujeitas a validade e adequação. Identifique finalidade, limites, duração e efeito, sem impor cliff ou prazo de mercado como lei. Na cláusula de foro, verifique vínculo e requisitos legais atuais em vez de escolher foro aleatório.
</passo3_construcao>

<passo4_evidencia>
EVIDÊNCIA. Vincule cada regra material à fonte oficial e ao tipo; confira a redação atual do CC, LSA e normas registrais ou setoriais pertinentes. Distingua artigo, síntese e escolha contratual. Capital reduzido, por si só, não prova abuso do art. 50 do CC: examine desvio de finalidade/confusão patrimonial e requisitos concretos, sem garantia de irresponsabilidade universal. Remuneração, lucros e incentivos exigem análise societária, contábil e tributária vigente, sem presumir isenção ou vínculo trabalhista.
</passo4_evidencia>

<passo5_formatacao>
FORMATAÇÃO. Entregue minuta numerada, anexos/quadro de participações e notas de revisão separadas do texto para assinatura. Em checklist, aponte registro competente, documentos e assinaturas, viabilidade/licenças, publicações exigíveis e fontes dos prazos. Não prometa validade ou aceitação pela Junta; não invente custo ou dispense formalidade apenas pela vontade dos sócios.
</passo5_formatacao>

Dados: tipo e modalidade; sócios e representação; qualificação e regime de bens pertinentes; denominação; objeto e CNAEs conhecidos; sede; capital total; participações; integralização e comprovação de bens; administração/poderes; remuneração; distribuição de resultados; exercício; prazo; cláusulas especiais; atos anteriores e restrições. Solicite somente o que faltar para o caso.

## Dicas

• Ltda. unipessoal: art. 1.052, §§ 1º e 2º, não um inexistente parágrafo único atual.
• MEI é enquadramento e SLU é Ltda. com sócio único; identifique os atos societários e tributários efetivamente necessários.
• Os quóruns da Ltda. mudaram com a Lei 14.451/2022. Confira arts. 1.061/1.076 e regras especiais, sem confundir instalação com deliberação.
• Art. 1.057 não cria preferência universal de compra; redija a preferência contratual se desejada e compatível com o regime.
• Capital baixo não basta para desconsideração pelo art. 50. Vesting, proteção patrimonial e distribuição de lucros não afastam os requisitos legais nem a revisão do caso.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 1 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
