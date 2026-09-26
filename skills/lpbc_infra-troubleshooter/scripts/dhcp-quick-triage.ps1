<#
.SYNOPSIS
    Triagem rapida para o sintoma "maquinas sem IP" / falha de DHCP.
    Rodar no servidor DHCP (geralmente o Domain Controller), como Administrador.

.DESCRIPTION
    Cobre o caminho de diagnostico mais comum para esse sintoma de emergencia,
    descrito em references/domain-controller.md. Roda os comandos que mais
    rapido isolam a causa: servico, escopo ativo, e esgotamento de enderecos.

.EXAMPLE
    .\dhcp-quick-triage.ps1
#>

Write-Host "`n=== SERVICO DHCP ===" -ForegroundColor Cyan
Get-Service DHCPServer

Write-Host "`n=== ESCOPOS ===" -ForegroundColor Cyan
Get-DhcpServerv4Scope

Write-Host "`n=== ESTATISTICAS DOS ESCOPOS (uso/esgotamento) ===" -ForegroundColor Cyan
Get-DhcpServerv4ScopeStatistics

Write-Host "`n=== EVENTOS RECENTES DO SERVICO DHCP ===" -ForegroundColor Cyan
Get-WinEvent -LogName "Microsoft-Windows-Dhcp-Server/Operational" -MaxEvents 20 -ErrorAction SilentlyContinue |
    Where-Object { $_.LevelDisplayName -eq "Error" -or $_.LevelDisplayName -eq "Warning" } |
    Select-Object TimeCreated, LevelDisplayName, Message

Write-Host "`nProximo passo: confirme se a subnet/VLAN do cliente afetado tem um escopo ATIVO e com IPs livres acima." -ForegroundColor Yellow
Write-Host "Se nao houver escopo para a VLAN, verifique DHCP Relay no roteador/switch (ver references/mikrotik.md)." -ForegroundColor Yellow
