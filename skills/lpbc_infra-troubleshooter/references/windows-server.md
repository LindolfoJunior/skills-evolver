# Windows Server 2019 Standard (nível Sistema Operacional)

Cobre o que é comum a qualquer servidor Windows Server 2019, independente do papel (DC, RDS, File Server, Print Server). Para o papel específico, consulte o arquivo de referência correspondente.

## Comandos de diagnóstico essenciais

```powershell
# Identificação e roles instaladas
Get-ComputerInfo | Select-Object WindowsProductName, OsBuildNumber, CsName
Get-WindowsFeature | Where-Object {$_.InstallState -eq "Installed"}

# Recursos do sistema
Get-CimInstance Win32_OperatingSystem | Select-Object `
  @{N='TotalRAM_GB';E={[math]::Round($_.TotalVisibleMemorySize/1MB,2)}}, `
  @{N='FreeRAM_GB';E={[math]::Round($_.FreePhysicalMemory/1MB,2)}}
Get-Volume | Select-Object DriveLetter, FileSystemLabel, SizeRemaining, Size
Get-Counter '\Processor(_Total)\% Processor Time'

# Atualizações
Get-HotFix | Sort-Object InstalledOn -Descending | Select-Object -First 10

# Backup
Get-WBSummary
wbadmin get versions

# Eventos recentes de erro
Get-WinEvent -LogName System -MaxEvents 30 | Where-Object {$_.LevelDisplayName -eq "Error"}
Get-WinEvent -LogName Application -MaxEvents 30 | Where-Object {$_.LevelDisplayName -eq "Error"}

# Uptime
(Get-CimInstance Win32_OperatingSystem).LastBootUpTime
```

## Problemas comuns e correções

**Servidor lento / RAM baixa:**
1. Confirme RAM total e livre — servidores multifuncionais (DC + DHCP + DNS + File Server no mesmo host, por exemplo) com pouca RAM (4 GB ou menos) são um padrão comum de problema em ambientes pequenos.
2. Identifique processos consumindo mais recurso: `Get-Process | Sort-Object WS -Descending | Select-Object -First 10`.
3. Se for estrutural (servidor subdimensionado para os papéis que carrega), isso é uma recomendação de melhoria, não um "bug" — documente para o usuário como achado, não conserte sozinho sem alinhar expectativa (upgrade de hardware/VM não é algo para decidir no meio de um troubleshooting).

**Disco cheio:**
1. `Get-Volume` para identificar o drive.
2. Verifique logs do Windows, arquivos temporários, e WinSXS/component store como causas comuns (`Dism /Online /Cleanup-Image /AnalyzeComponentStore`).

**Backup não está rodando / falhando:**
1. `Get-WBSummary` mostra o status do último job.
2. Verifique espaço no destino do backup e permissões da conta usada pelo Windows Server Backup.

## Cuidados antes de alterar

- Antes de reiniciar qualquer servidor de produção, confirme quais papéis ele carrega (`Get-WindowsFeature`) — um servidor multifuncional pode estar fazendo papel de DC, DHCP e File Server ao mesmo tempo, e o impacto de reiniciar é maior do que parece.
- Não remova roles/features sem confirmar que nada depende deles em produção.
