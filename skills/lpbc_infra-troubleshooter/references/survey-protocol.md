# Levantamento Completo (Survey Protocol)

Use este arquivo apenas quando o caso justificar um levantamento completo: onboarding de um cliente/ambiente novo, ou pedido explícito de baseline antes de qualquer mudança. Para sintomas pontuais, use o arquivo de referência da tecnologia específica em vez deste.

## Como conduzir

1. Pergunte primeiro: "Posso fazer um levantamento completo da infraestrutura atual antes de prosseguir? Isso ajuda a ter uma visão clara do ambiente como baseline." Se o usuário recusar, peça apenas o contexto mínimo do componente afetado (nome/IP do servidor, configuração atual do serviço em questão) e prossiga direto para o arquivo de referência relevante.
2. Se aceitar, colete em **batches pequenos**, um por vez, aguardando o resultado antes de pedir o próximo (evita pedir 30 comandos de uma vez e perder o usuário no meio do caminho).
3. Adapte os batches ao que existe no ambiente — não peça comandos de RDS se o usuário já disse que não tem RDS, por exemplo. Pergunte cedo quais componentes existem (RDS? VPN? switches gerenciáveis? quantos DCs?) para não desperdiçar idas e voltas.
4. Ao final, consolide tudo em um resumo estruturado (visão geral por sistema) e destaque achados que pareçam problemas ou riscos, mesmo que não tenham sido o motivo da consulta — mas não corrija nada ainda sem alinhar prioridade com o usuário.

## Batch 1 — Active Directory & DNS

Executar no Domain Controller (PowerShell como Admin):

```powershell
Get-ADForest | Select-Object Name, ForestMode, RootDomain, Domains
Get-ADDomain | Select-Object Name, DomainMode, PDCEmulator, InfrastructureMaster, RIDMaster
netdom query fsmo
Get-ADDomainController -Filter * | Select-Object Name, IPv4Address, OperatingSystem, Site
Get-DnsServerZone | Format-Table ZoneName, ZoneType, IsReverseLookupZone
Get-DnsServerForwarder
```

## Batch 2 — Rede e Sistema Operacional

```powershell
Get-NetIPConfiguration
Get-NetRoute | Format-Table DestinationPrefix, NextHop, InterfaceAlias
Test-Connection -ComputerName 8.8.8.8 -Count 2

Get-ComputerInfo | Select-Object WindowsProductName, OsBuildNumber
Get-WindowsFeature | Where-Object {$_.InstallState -eq "Installed"}
Get-CimInstance Win32_OperatingSystem | Select-Object `
  @{N='TotalRAM_GB';E={[math]::Round($_.TotalVisibleMemorySize/1MB,2)}}, `
  @{N='FreeRAM_GB';E={[math]::Round($_.FreePhysicalMemory/1MB,2)}}
Get-Volume | Select-Object DriveLetter, SizeRemaining, Size
```

## Batch 3 — Pergunta de escopo antes de continuar

Antes do próximo batch, pergunte ao usuário:
1. Tem RDS configurado? Em qual(is) servidor(es)?
2. Tem VPN (ex: pfSense ↔ MikroTik)? Quais IPs?
3. Tem switches L3 gerenciáveis? Quais marcas/modelos e IPs de gerência?
4. Tem servidor de impressão dedicado? Quais impressoras de rede existem?
5. Tem mais de um Domain Controller? Quais?

Só rode os batches seguintes para os componentes que o usuário confirmar que existem.

## Batch 4 — RDS (se existir)

```powershell
Get-RDServer -ErrorAction SilentlyContinue
Get-RDSessionCollection -ErrorAction SilentlyContinue
Get-RDLicenseConfiguration -ErrorAction SilentlyContinue
```

## Batch 5 — VPN e rede (se existir)

No MikroTik (ver `mikrotik.md`):
```
/ip address print
/ip ipsec active-peers print
```

No pfSense (ver `pfsense.md`) ou OPNsense (ver `opnsense.md`), via WebUI: status de IPsec e gateways. Se houver par de firewall em alta disponibilidade, confirme o estado do CARP (ver `firewall-ha-carp.md`).

## Batch 6 — Switches gerenciáveis (se existir)

Peça o comando de visualização de VLANs apropriado à marca identificada (ver `references/switches.md` para a sintaxe de cada uma: HP ProVision, HP Comware/3Com, ou Intelbras).

## Consolidação

Apresente o resultado em um resumo único, organizado por sistema (AD/DNS, Rede/SO, RDS, VPN, Switches), destacando no final uma seção de **observações/riscos identificados** — por exemplo: papéis FSMO concentrados em um único servidor, RAM baixa em servidor crítico, escopo DHCP único atendendo várias VLANs, etc. Isso vira a base para priorizar próximas ações com o usuário.
