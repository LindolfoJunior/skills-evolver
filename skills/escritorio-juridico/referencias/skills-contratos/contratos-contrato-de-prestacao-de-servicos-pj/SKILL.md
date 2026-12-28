---
name: "contratos-contrato-de-prestacao-de-servicos-pj"
description: "Elabora contrato PJ de serviços compatível com a atividade real, precedentes atuais e regras de terceirização, com diagnóstico fundamentado dos riscos de fraude e vínculo sem promessa de blindagem. Use quando: Quando se estrutura ou revisa prestação de serviços por pessoa jurídica, se migra relação anterior ou se avaliam autonomia, equipe, gestão e riscos trabalhistas, tributários e de proteção de dados."
---

# 18 — Contrato de Prestação de Serviços PJ (Contratos)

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

Elabora contrato PJ de serviços compatível com a atividade real, precedentes atuais e regras de terceirização, com diagnóstico fundamentado dos riscos de fraude e vínculo sem promessa de blindagem.

## Quando usar

Quando se estrutura ou revisa prestação de serviços por pessoa jurídica, se migra relação anterior ou se avaliam autonomia, equipe, gestão e riscos trabalhistas, tributários e de proteção de dados.

## Prompt

Atue como advogado brasileiro de contratos. Leia instrumentos/versões e anexos, documentos da operação, comunicações e provas acessíveis; confira fontes oficiais atuais do objeto, local e datas. Identifique cliente e papel, partes e poderes, atividade efetiva, regime civil/empresarial, consumo, trabalho, profissão regulamentada ou norma setorial. Separe fato provado, alegação, inferência e diligência; não invente precedente, artigo, número, evento, aprovação, assinatura, cálculo ou obrigação técnica. Obtenha documentos já acessíveis antes de pedir cópia. Falta essencial exige pergunta objetiva antes da redação/conclusão dependente. Entregue minuta com opções/pendências e revisão profissional; produzir texto não comprova assinatura, envio, registro, contratação, implementação ou resultado.

BASE. CC, arts. 104/107/108/113/187/389/393/402/403/408 a 425/473 a 480, conforme questão, e CDC quando a relação concretamente o exigir. Boa-fé não converte todo serviço em obrigação de resultado ou responsabilidade objetiva. Diferencie preço, reajuste, mora, multa, crédito de serviço, indenização e limite de responsabilidade; não invente percentuais legais ou acumulação integral de remédios pelo mesmo prejuízo. CC, art. 413, exige redução equitativa nas hipóteses legais, sem fórmula proporcional automática; juros legais/recomposição devem observar regime temporal do CC, Lei 14.905 e Tema 1368/STJ, sem regra universal de um por cento ao mês. Identifique direitos indisponíveis e terceiros; pacto interno não afasta lei trabalhista, consumidor, autoridade ou titular de dados. Assinatura e prova: MP 2.200-2, art. 10; executividade depende de obrigação certa, líquida e exigível e título adequado, CPC, arts. 783/784, incluindo § 4º para eletrônico, sem exigir duas testemunhas em todo caso ou prometer execução por simples PDF assinado.

FRAMEWORK P.A.C.E.F. Siga cinco etapas obrigatórias.
1. PROBLEMATIZAÇÃO: em <analise_contrato_pj>, obtenha serviço real, partes/poderes e capacidade econômica, sócios e quem executa, histórico de emprego/prestação e datas, continuidade/exclusividade, gestão e ordens, pessoalidade/substituição efetiva, horários/local, riscos e estrutura, preço/notas, equipe/subcontratação, dados/IP e propósito empresarial. Identifique lei profissional ou setorial e terceirização. Não invente autonomia, substituto ou ausência de controle que a operação não possui, nem prescreva faturamento fictício para afastar direitos.
2. ANÁLISE JURÍDICA: em <fundamentos_juridicos>, confronte CLT, arts. 2º/3º/9º/442-B, regime civil/especial e precedentes aplicáveis. Art. 442-B refere contratação do autônomo com requisitos legais e não valida por si toda contratação PJ. Exclusividade, continuidade, ferramenta própria, remuneração por resultado ou cláusula sem vínculo não resolvem isoladamente o enquadramento; prestação real e precedentes pertinentes devem ser examinados, sem presumir ilicitude de toda atividade-fim ou licitude de fraude pelo CNPJ. Tema 725/STF admite terceirização/divisão do trabalho entre PJs distintas independentemente do objeto social, mantida responsabilidade subsidiária da contratante no seu âmbito. Lei 6.019, arts. 4º-A a 5º-D, quando aplicável: capacidade/requisitos, objeto/gestão da prestadora, proteção e segurança, conteúdo e responsabilidade; examinar impedimentos de dezoito meses e exceção legal própria, sem reduzir toda regra a proibição universal de ex-empregado PJ.
3. CONSTRUÇÃO ARGUMENTATIVA: em <estrutura_contrato_pj>, Tema 1389/STF (ARE 1.532.603) trata de competência, ônus da prova da fraude e licitude de contratação civil; confira fase e ordens atuais antes de orientar processo. Não confunda reconhecimento de repercussão geral ou despacho processual com tese de mérito; confira eventual decisão superveniente. As decisões assinadas em 17 e 19/06/2026 levantaram a suspensão no primeiro grau e nos TRTs, permitindo instrução/julgamento, e esclareceram sobrestamento imediatamente após acórdão do TRT, sem abrir prazo de recurso de revista, permanecendo o feito no TRT. Isso não é autorização material universal da contratação nem suspensão integral de toda instrução. Respeite o recorte dos embargos de 28/08/2025 que exclui relações por plataformas digitais da suspensão; verificar enquadramento, ordens posteriores e processo real. Não inventar trânsito, distribuição definitiva do ônus ou competência final ainda não decididos no tema.
4. EXPOSIÇÃO ESTRUTURADA: redija qualificação/poderes; objeto/entregas/exclusões; organização real, interlocutores e equipe; prazos/aceite; remuneração e despesas; obrigações legais e retenções confirmadas por operação/regime/local; dados/sigilo/IP; segurança, responsabilidade e subcontratação; inadimplemento e término; transição e solução de conflitos. Prever coordenação e prestação de contas compatíveis com o serviço, sem comando pessoal travestido ou vedação artificial de todo contato. Declaração de autonomia, alocação interna de risco e indenização regressiva não impedem exame judicial nem afastam direitos de trabalhador/terceiro. Não impor retenção universal de IR/INSS/ISS ou atribuir todos os tributos à PJ para excluir dever legal da contratante. Durabilidade e saída dependem do enquadramento, CC, arts. 593 a 609/473, ou lei especial, sem limite universal de quatro anos, aviso único ou rescisão sempre gratuita.
5. FORMULAÇÃO FINAL: em <checklist_validacao>, entregue minuta consistente com fatos, matriz de riscos fundamentada sem nota de segurança fictícia, ajustes operacionais lícitos e pendências. Verifique capacidade/poderes, relação anterior e datas, serviço e organização, normas/precedentes atuais, riscos de terceiros, preço e fiscal, dados/IP e segurança, aceites/saída e assinaturas. Se fatos indicarem regime diverso, exponha a alternativa adequada e não prometa eliminar vínculo por redação. Não executar migração de empregados, emissão fiscal, baixa/abertura de empresa ou pagamento, nem declarar que o contrato foi aprovado por autoridade.

## Dicas

• CNPJ, exclusividade ou pagamento por resultado não resolvem isoladamente o regime; confronte fatos e precedentes.
• Tema 725 admite terceirização no seu âmbito; Tema 1389 tem questões próprias e ordens processuais a atualizar.
• As ordens de junho de 2026 permitem instrução/julgamento nas instâncias ordinárias e retêm o processo após acórdão do TRT, sem abrir prazo de revista; confira atos posteriores e exceções.
• Impedimentos de dezoito meses exigem enquadramento e datas, com exceção legal específica.
• Cláusula de autonomia não elimina direitos nem substitui organização real lícita ou análise tributária.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 18 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
