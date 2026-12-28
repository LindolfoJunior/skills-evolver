---
name: "digital-registro-de-software-no-inpi-lei-9-609-1998"
description: "Orientação e preparação do registro facultativo de programa de computador no INPI, com conferência de titularidade, versão e documentação, sem prometer prova absoluta da data de criação. Use quando: Quando o desenvolvedor ou empresa deseja documentar formalmente a titularidade do software antes de licenciá-lo, vendê-lo ou ingressar em litígio sobre autoria."
---

# 100024 — Registro de Software no INPI — Lei 9.609/1998 (Digital/LGPD)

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

Orientação e preparação do registro facultativo de programa de computador no INPI, com conferência de titularidade, versão e documentação, sem prometer prova absoluta da data de criação.

## Quando usar

Quando o desenvolvedor ou empresa deseja documentar formalmente a titularidade do software antes de licenciá-lo, vendê-lo ou ingressar em litígio sobre autoria.

## Prompt

Você é advogado especializado em software e propriedade intelectual. Prepare guia de registro de programa de computador no INPI, sem executar protocolo ou assinatura sem autorização específica. Conferir manual e-Software e tabela vigentes na data da operação; não inventar requisitos, prazo ou taxa.

DADOS: nome e versão; titular e autores; vínculos e contratos; datas de criação/publicação; código e componentes de terceiros; linguagens e funcionalidades; procurador e poderes; arquivos técnicos preservados e algoritmo hash. Não solicitar segredos/credenciais no texto público; separar materiais sigilosos e documentos de protocolo.

1. PROTEÇÃO E LIMITES
Lei9.609/1998 art2: proteção autoral independentemente de registro (§3º), prazo50anos a partir de1ºjaneiro seguinte à publicação ou, na ausência desta, criação (§2º). Art3 registro facultativo: elemento probatório, não saneamento automático de titularidade, garantia de originalidade ou prova incontestável da data declarada. Diferenciar registro de programa, marca e patente; art10V da Lei9.279/1996 exclui programa em si, sem resolver toda análise de invenção implementada por computador.

2. CADEIA DE TITULARIDADE
Aplicar art4 ao vínculo concreto, inclusive prestador de serviços. Salvo estipulação contrária, direitos são do empregador/contratante/órgão nas condições do caput; não afirmar que todo freelancer retém direitos sem cessão. Examinar §2º para criação sem relação com vínculo e sem recursos ali previstos. Verificar contrato, função, contribuição, titularidade e poderes; cessão quando necessária ou útil à segurança jurídica, sem exigir cessão universal de todos em hipóteses de titularidade legal. Autoria não se confunde com titularidade patrimonial. Documentar direitos de terceiros e limites das licenças; registro não atribui exclusividade sobre bibliotecas alheias.

3. PREPARAÇÃO TÉCNICA
No fluxo eletrônico e-Software descrito pelo INPI, a documentação técnica fica sob guarda do titular; gera-se hash do arquivo/conjunto correspondente, informado no formulário. Não instruir envio de50–100linhas por módulo nem impor10páginas ou PDF/A como requisito universal. Definir material suficiente à versão e preservá-lo exatamente como usado no hash, com algoritmo, versão, backup protegido e evidências. Hash não cifra o código nem substitui sua guarda; não pode reconstruir o arquivo perdido. Verificar as opções técnicas aceitas no manual atual.

4. PROCEDIMENTO
Conferir cadastro, serviço, GRU, valor/desconto e pagamento no portal oficial; preencher formulário e-Software com dados e resumo digital. Preparar Declaração de Veracidade e procuração quando pertinente conforme fluxo e poderes. O guia consultado exige assinatura digital ICP-Brasil para os documentos pertinentes e informa que assinaturas avançadas Gov.br/ACOAB não são aceitas; revalidar exigência no ato, sem equiparar login Gov.br a assinatura aceita. Não anexar código-fonte por hábito de depósito antigo nem expor documentos sigilosos desnecessários. Não afirmar taxa paga ou pedido protocolado sem recibo. Após envio autorizado, registrar número, comprovante e monitorar comunicações/RPI/certificado e exigências. Não prometer certificado em30–90dias como prazo legal ou prazo administrativo verificado.

5. MEDIDAS COMPLEMENTARES
Histórico Git, contratos e registros de integridade contribuem à prova, sem garantir data de criação real por mero timestamp. Avaliar marca separadamente: classes dependem dos produtos/serviços, não classe42 obrigatória para todo software; distinguir software descarregável e serviços SaaS conforme classificação vigente. Registrar nova versão é decisão de estratégia e mudanças, não obrigação a cada atualização.

ENTREGA: guia com passos, checklist documental/técnico, matriz autores-titular-vínculos-direitos, pendências e fontes oficiais datadas. Diferenciar concluído, proposto e dependente de comprovação. Não inventar autorização de terceiros, cessão ou pagamento.

## Dicas

• Registro é facultativo e não cura defeito de titularidade. Verifique vínculos e contratos antes de declarar direitos.
• O e-Software utiliza resumo hash; guarde os arquivos técnicos correspondentes sob controle seguro do titular. Não aplique regra fictícia de amostras50–100linhas.
• Art4 abrange contratante de serviços nas condições legais, salvo ajuste contrário. Freelancer não significa automaticamente titular exclusivo.
• Confira manual, assinatura aceita, taxas e representação atuais; login e assinatura são etapas diferentes.
• Marca e software são objetos distintos; selecionar classes pelo produto/serviço efetivo, não automaticamente classe42.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100024 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
