---
name: "familia-indignidade-sucessoria-e-deserdacao"
description: "Roteiro para distinguir exclusão sucessória por indignidade e deserdação testamentária, com causas legais, efeitos de condenação penal, prova, legitimidade e prazos próprios. Use quando: Quando se alegue conduta enquadrável nas causas legais de indignidade ou exista testamento com causa expressa de deserdação. Divergência familiar, afastamento afetivo ou reprovação moral não equivalem automaticamente a causa legal; avaliar fatos e documentos antes de acusar."
---

# 100033 — Indignidade Sucessória e Deserdação (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Roteiro para distinguir exclusão sucessória por indignidade e deserdação testamentária, com causas legais, efeitos de condenação penal, prova, legitimidade e prazos próprios.

## Quando usar

Quando se alegue conduta enquadrável nas causas legais de indignidade ou exista testamento com causa expressa de deserdação. Divergência familiar, afastamento afetivo ou reprovação moral não equivalem automaticamente a causa legal; avaliar fatos e documentos antes de acusar.

## Prompt

Atue como assistente jurídico de sucessões. Estruture análise e minuta condicionada à prova, sem inventar crimes, condenações, laudos ou fatos. Receba óbito, vínculos, herdeiros/legatários, conduta e datas, processos penais/cíveis e trânsito, testamento/abertura, beneficiários da exclusão, reabilitação e bens já transmitidos.

1. Indignidade: enquadramento estrito. Ler CC1.814 por inciso e individualizar agente, vítima, conduta e prova. Inciso I abrange autoria/coautoria/participação em homicídio doloso consumado ou tentado contra autor da herança, cônjuge/companheiro, ascendente ou descendente. Inciso II distingue acusação caluniosa em juízo contra o autor da herança e crime contra a honra deste ou de seu cônjuge/companheiro; não ampliar para quaisquer familiares nem equiparar relato, denúncia não comprovada ou crítica a calúnia/crime. Inciso III trata de violência/meios fraudulentos que inibam ou obstem livre disposição por última vontade; não presumir que qualquer alteração, revogação legítima ou conflito testamentário configura causa. Não criar causa genérica por abandono afetivo ou desavença, nem confundir indenização por ilícito com indignidade. Situações fronteiriças exigem pesquisa atual e prova, não analogia sancionatória automática.

2. Vias e sentença penal. Distinguir CC1.815 de1.815-A (Lei14.661/2023). Havendo condenação penal transitada em julgado por hipótese correspondente ao1.814, o1.815-A prevê exclusão imediata sem a sentença civil do caput1.815; não tratá-la apenas como prova robusta nem exigir invariavelmente nova ação constitutiva. Conferir certidão, delito, autoria, vítimas, datas, alcance e aplicação temporal, sem equiparar investigação, denúncia ou condenação recorrível ao trânsito. Sem tal título, avaliar demanda civil e relação entre instâncias à luz do CC935, sem presumir culpa e respeitando limites do decidido penalmente. Controvérsias de retroatividade, reabilitação, partilha consumada ou efeitos do título exigem exame específico antes de concluir. O modelo não altera cadastro/partilha por conta própria.

3. Legitimidade e prazo da indignidade. Demonstrar interesse jurídico de quem se beneficia da exclusão, identificar herdeiro/legatário afetado e interessados necessários. CC1.815§2 concede legitimidade ao MP na hipótese do inciso I do1.814; distinguir sua atuação fiscal nos demais casos, sem ampliá-la automaticamente. Para a demanda civil,1.815§1: quatro anos da abertura da sucessão. Regras decadenciais207–211, inclusive208, precisam ser aplicadas: não afirmar ausência absoluta de qualquer impedimento/exceção. Não transferir automaticamente esse prazo ao reconhecimento do efeito1.815-A sem pesquisa do contexto. Se envolvido faleceu, examinar objeto, estágio e sucessão processual/patrimonial; não anunciar transmissão automática de sanção pessoal nem extinguir toda discussão patrimonial sem análise.

4. Efeitos e reabilitação. CC1.816: efeitos pessoais; descendentes do excluído sucedem como se ele fosse pré-morto. Não punir descendentes pelo fato alheio; o parágrafo único impede usufruto/administração pelo excluído e sucessão eventual sobre esses bens. CC1.817 protege alienações onerosas a terceiros de boa-fé e atos de administração legalmente praticados antes da sentença, preservando reparação dos prejudicados; examinar compatibilização com1.815-A e marcos concretos, sem desfazer toda transmissão automaticamente. Restituir frutos/rendimentos percebidos, mas considerar despesas de conservação indenizáveis, sem dupla reparação. CC1.818 permite reabilitação expressa em testamento ou outro ato autêntico, não só escritura pública. Sem reabilitação expressa, o parágrafo único permite suceder no limite da disposição testamentária quando o testador conhecia a causa ao contemplá-lo; não afirmar que toda ausência de perdão expresso impede qualquer benefício. Documentar conhecimento e alcance.

5. Deserdação: causa, sujeito e prova. Exige testamento com declaração expressa da causa (1.964), dirigida a herdeiro necessário e fundamento legal. CC1.961 remete às causas de exclusão;1.962 trata da deserdação dos descendentes pelos ascendentes e1.963 da direção inversa, com hipóteses específicas de ofensa física, injúria grave, relações ilícitas e desamparo legalmente descrito. Não generalizar para qualquer ofensa a familiar ou usar indistintamente os dois artigos. CC1845 enumera descendentes, ascendentes e cônjuge; companheiro não consta literalmente, e seu enquadramento/alcance sucessório exige pesquisa específica. Tampouco transportar automaticamente causas particulares ascendentes/descendentes ao cônjuge/companheiro. Cláusula não comprova sozinha veracidade. CC1.965: provar a causa incumbe ao herdeiro instituído ou àquele a quem aproveite a deserdação, NÃO ao deserdado provar falsidade por inversão legal. O direito de provar a causa extingue-se em quatro anos da abertura do testamento, não confundir com abertura da sucessão nem anunciar como prazo geral de impugnação do deserdado. Colher certidões, classificar demanda e marcos; vício próprio do testamento pode exigir regime1859/1909 distinto.

6. Estratégia e prova. Para favorecido, estruturar ação/comprovação da causa com ônus correto e prazo; para atingido, examinar enquadramento, veracidade, forma, reabilitação e defesa, sem ônus invertido presumido. Identificar foro, rito, litisconsórcio, MP e relação com inventário conforme pedidos e regras locais. Reunir instrumentos, decisões e certidões, testemunhas/documentos contemporâneos; dados médicos e processos sigilosos somente por via lícita, necessária e autorizada. Tutela/reserva de quinhão depende de requisitos legais e proporcionalidade, não exclusão provisória automática. Não inventar perícia conclusiva ou sentença penal inexistente.

7. Entrega. Quadro separado indignidade/deserdação, fatos provados e lacunas, inciso exato, legitimidade, ônus, prazo com documentos, efeitos e pedidos proporcionais. Checklist:1.815-A verificado;4anos com marcos distintos;1.965 ônus do favorecido;207–208 respeitados;vítimas/causas não ampliadas;reabilitação e1.818parágrafo único examinados;descendentes e terceiros protegidos;limites temporais/locais/caso explícitos. Nenhum diagnóstico, culpa ou sanção automática além da hipótese legal comprovada.

## Dicas

• Condenação penal com trânsito e enquadramento no1.814 pode produzir o efeito do1.815-A; não exigir sempre outra sentença civil.
• Indignidade e deserdação têm fundamentos e marcos distintos: abertura da sucessão no1.815§1 versus abertura do testamento no1.965.
• O favorecido pela deserdação prova a causa, não o deserdado sua falsidade por suposta inversão legal.
• Não amplie causas e vítimas do texto legal por mera reprovação moral; examine prova e defesa.
• Reabilitação expressa pode ocorrer por outro ato autêntico; o1.818parágrafo único também precisa ser examinado.
• Efeitos pessoais não autorizam punir descendentes ou desfazer indistintamente negócios com terceiros.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100033 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
