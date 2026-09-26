<#
.SYNOPSIS
    Levantamento de baseline: Active Directory, DNS, rede e SO.
    Rodar no Domain Controller, como Administrador.

.DESCRIPTION
    Cobre os Batches 1 e 2 de references/survey-protocol.md.
    Use quando precisar de um baseline rápido sem digitar os comandos manualmente.

.PARAMETER DnsZoneName
    Nome da zona DNS a inspecionar (ex: "empresa.local"). Opcional —
    se omitido, apenas lista as zonas existentes sem detalhar registros.

.EXAMPLE
    .\ad-dns-network-survey.ps1 -DnsZoneName "ideias.int"
#>

param(
    [string]$DnsZoneName
)

Write-Host "`n=== AD FOREST / DOMAIN ===" -ForegroundColor Cyan
Get-ADForest | Select-Object Name, ForestMode, RootDomain, Domains
Get-ADDomain | Select-Object Name, DomainMode, PDCEmulator, InfrastructureMaster, RIDMaster
netdom query fsmo

Write-Host "`n=== DOMAIN CONTROLLERS ===" -ForegroundColor Cyan
Get-ADDomainController -Filter * | Select-Object Name, IPv4Address, OperatingSystem, Site

Write-Host "`n=== DNS ZONES ===" -ForegroundColor Cyan
Get-DnsServerZone | Format-Table ZoneName, ZoneType, IsReverseLookupZone
Get-DnsServerForwarder

if ($DnsZoneName) {
    Write-Host "`n=== DNS RECORDS ($DnsZoneName) ===" -ForegroundColor Cyan
    Get-DnsServerResourceRecord -ZoneName $DnsZoneName -RRType A | Format-Table HostName, RecordData
}

Write-Host "`n=== NETWORK ===" -ForegroundColor Cyan
Get-NetIPConfiguration
Get-NetRoute | Format-Table DestinationPrefix, NextHop, InterfaceAlias
Test-Connection -ComputerName 8.8.8.8 -Count 2 | Select-Object Address, StatusCode

Write-Host "`n=== OPERATING SYSTEM ===" -ForegroundColor Cyan
Get-ComputerInfo | Select-Object WindowsProductName, OsBuildNumber
Get-WindowsFeature | Where-Object { $_.InstallState -eq "Installed" } | Select-Object Name

Write-Host "`n=== MEMORY ===" -ForegroundColor Cyan
Get-CimInstance Win32_OperatingSystem | Select-Object `
    @{N = 'TotalRAM_GB'; E = { [math]::Round($_.TotalVisibleMemorySize / 1MB, 2) } }, `
    @{N = 'FreeRAM_GB'; E = { [math]::Round($_.FreePhysicalMemory / 1MB, 2) } }

Write-Host "`n=== DISK ===" -ForegroundColor Cyan
Get-Volume | Select-Object DriveLetter, SizeRemaining, Size

Write-Host "`nLevantamento concluido." -ForegroundColor Green
