# File Server (SMB, NTFS, DFS)

Cobre compartilhamentos SMB, permissões NTFS, DFS Namespace/Replication, cotas e shadow copies em Windows Server 2019.

## Informações mínimas para diagnosticar

- O problema é de acesso (permissão), de performance, ou de espaço/sincronização?
- O compartilhamento é local em um servidor só, ou faz parte de um namespace DFS com múltiplos servidores?
- Quantos usuários são afetados?

## Comandos de diagnóstico essenciais

```powershell
# Compartilhamentos e permissões
Get-SmbShare
Get-SmbShareAccess -Name "<nome-do-share>"
Get-Acl "<caminho-da-pasta>" | Format-List

# Sessões e conexões ativas
Get-SmbSession
Get-SmbOpenFile

# DFS (se aplicável)
Get-DfsnRoot
Get-DfsnFolder -Path "\\<dominio>\<namespace>"
Get-DfsrState                       # estado de replicação
dfsrdiag replicationstate

# Espaço e cotas
Get-Volume
Get-FsrmQuota -Path "<caminho>"     # se File Server Resource Manager estiver instalado

# Shadow copies (versões anteriores)
vssadmin list shadows
```

## Problemas comuns e correções

**Usuário sem acesso a uma pasta/compartilhamento:**
1. Verifique permissão de compartilhamento (`Get-SmbShareAccess`) E permissão NTFS (`Get-Acl`) — o acesso efetivo é o mais restritivo dos dois.
2. Confirme se o usuário está no grupo correto (de domínio) usado na ACL.
3. `Get-SmbSession` mostra se há uma sessão antiga "presa" — às vezes desconectar e reconectar resolve sintomas de cache de permissão no cliente.

**Servidor de arquivos lento:**
1. `Get-SmbOpenFile` e `Get-SmbSession` para ver volume de conexões/arquivos abertos simultâneos.
2. Verifique recursos do servidor (ver `windows-server.md`) — RAM e disco (especialmente se for HDD em vez de SSD) são causas comuns.
3. Antivírus fazendo varredura em tempo real de compartilhamentos grandes é uma causa frequente e às vezes esquecida.

**Replicação DFS atrasada ou parada:**
1. `dfsrdiag replicationstate` e `Get-DfsrState` mostram o estado atual.
2. Backlogs grandes podem ser causados por arquivos muito grandes, link lento entre sites, ou o serviço DFSR parado em um dos membros (`Get-Service DFSR`).

## Projeto comum: tiering de arquivos (cache local + arquivamento remoto)

Um padrão de melhoria recorrente nesse tipo de ambiente é usar **DFS Namespace + Replication** ou, mais precisamente para o caso de "arquivos recentes ficam locais, antigos migram para um servidor remoto com link de reidratação", uma combinação de:

- **File Server Resource Manager (FSRM)** com regras de gerenciamento de arquivos (File Management Tasks) para mover, por idade, arquivos do servidor local para o remoto.
- Um **stub/link** no local de origem após a migração, para que o acesso do usuário dispare uma cópia de volta (isso normalmente é implementado com FSRM File Management Tasks + scripts customizados, já que o Windows Server nativo não tem um "tiering com stub transparente" pronto como o Azure File Sync tem — vale considerar Azure File Sync se a meta final é exatamente esse comportamento de tiering com stub).

Ao planejar esse tipo de projeto, primeiro levante: volume de dados, padrão de acesso real (quantos arquivos realmente são "recentes" vs antigos), e se existe orçamento/apetite para Azure File Sync (resolve o caso de uso quase pronto) versus solução 100% on-premise com FSRM + scripts (mais trabalho de manutenção).

## Cuidados antes de alterar

- Mudar permissões em uma pasta raiz com muitas subpastas propaga para baixo — confirme o escopo antes.
- Tarefas de movimentação automática de arquivos (FSRM File Management Tasks) devem ser testadas primeiro em modo "report only" antes de ativar a movimentação real.
