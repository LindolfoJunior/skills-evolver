# Remote Desktop Services (RDS)

Cobre Connection Broker, Session Host, Gateway, Web Access, Licensing e coleções de RemoteApp/Desktop em Windows Server 2019.

## Informações mínimas para diagnosticar

- Qual papel está envolvido (Session Host, Gateway, Licensing, Broker)? Pode haver mais de um servidor.
- O problema afeta todos os usuários ou um grupo/usuário específico?
- É erro de licenciamento, de conexão, ou de desempenho dentro da sessão?

## Comandos de diagnóstico essenciais

```powershell
# Topologia RDS (rodar no servidor com a role RDS-CONNECTION-BROKER)
Get-RDServer
Get-RDSessionCollection
Get-RDSessionCollectionConfiguration -CollectionName "<nome>"
Get-RDUserSession

# Licenciamento
Get-RDLicenseConfiguration
Get-RDLicenseDiagnostics -Server <connection-broker>

# No Session Host
Get-Service TermService, SessionEnv, UmRdpService
qwinsta                 # lista sessões ativas/desconectadas
Get-WinEvent -LogName "Microsoft-Windows-TerminalServices-LocalSessionManager/Operational" -MaxEvents 30
```

## Problemas comuns e correções

**Erro de licenciamento (ex: "não há licenças RDS disponíveis" ou contagem expirando):**
1. `Get-RDLicenseDiagnostics` no Connection Broker identifica o problema específico (servidor de licença não encontrado, modo errado — Per User vs Per Device, licenças insuficientes).
2. Confirme o modo de licenciamento configurado (`Get-RDLicenseConfiguration`) corresponde ao tipo de licença comprada.
3. Isso normalmente é um problema de configuração ou de licenças insuficientes, não algo para "contornar" tecnicamente — comunique claramente a causa ao usuário.

**Usuário não consegue conectar (RDP falha):**
1. Verifique se o serviço Remote Desktop está rodando no Session Host: `Get-Service TermService`.
2. Verifique se o usuário está no grupo "Remote Desktop Users" ou tem permissão na coleção.
3. Se usa Gateway, verifique conectividade e certificado do RD Gateway (certificado expirado é causa comum).
4. `qwinsta` no Session Host mostra se há sessões "travadas" (Disc) consumindo limite de sessões simultâneas.

**Sessão lenta / app remota travando:**
1. Verifique recursos do Session Host (RAM/CPU) — RDS é sensível a RAM insuficiente com múltiplos usuários simultâneos.
2. Verifique se há um processo específico consumindo recursos dentro das sessões.

## Cuidados antes de alterar

- Reiniciar o Connection Broker ou Session Host desconecta sessões ativas de todos os usuários conectados àquele servidor — avise antes e, se possível, peça para fazer fora do horário de pico.
- Mudanças no modo de licenciamento (Per User/Per Device) não são triviais de revisar depois — confirme com o usuário antes de alterar.
