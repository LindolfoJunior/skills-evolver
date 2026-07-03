# Print Server

Cobre servidor de impressão Windows (spooler, drivers, filas, deployment via GPO).

## Informações mínimas para diagnosticar

- O problema é em uma impressora específica, em todas, ou em um usuário/máquina específico tentando imprimir em qualquer impressora?
- A impressora está conectada via servidor de impressão (compartilhada) ou diretamente na rede/máquina?
- Quando começou — após atualização do Windows, troca de driver, ou mudança de rede?

## Comandos de diagnóstico essenciais

```powershell
# No servidor de impressão
Get-Printer | Select-Object Name, PrinterStatus, PortName, DriverName
Get-PrintJob -PrinterName "<nome-da-impressora>"
Get-Service Spooler
Get-PrinterDriver | Select-Object Name, Manufacturer, DriverVersion

# Conectividade até a impressora (se for de rede)
Test-NetConnection -ComputerName <ip-da-impressora> -Port 9100

# Eventos do spooler
Get-WinEvent -LogName "Microsoft-Windows-PrintService/Admin" -MaxEvents 30
```

## Problemas comuns e correções

**Fila de impressão travada (trabalhos não saem):**
1. `Get-PrintJob` para ver o que está na fila e o status.
2. Reinicie o serviço de spooler: `Restart-Service Spooler -Force`. Isso limpa a fila em memória — trabalhos pendentes serão perdidos, avise o usuário antes.
3. Se persistir, limpe a pasta de spool manualmente: `C:\Windows\System32\spool\PRINTERS` (com o serviço parado) e reinicie o serviço.

**Impressora não imprime de uma máquina específica, mas funciona de outras:**
1. Confirme se o driver instalado na máquina é compatível (32/64 bits, mesma versão do servidor).
2. Teste conectividade direta: `Test-NetConnection -ComputerName <ip> -Port 9100` (porta padrão RAW/JetDirect).
3. Verifique se a impressora foi implantada via GPO (deployment de impressora) e se a política está sendo aplicada (ver `windows-client.md`, `gpresult /r`).

**Impressora aparece offline no servidor:**
1. Verifique conectividade de rede até o IP da impressora.
2. Confirme se o IP da impressora não mudou (impressoras de rede às vezes têm IP dinâmico se não configuradas com reserva no DHCP).

## Cuidados antes de alterar

- Reiniciar o serviço Spooler limpa todos os trabalhos em fila no servidor inteiro, não só da impressora com problema — avise o usuário se o servidor atende várias impressoras/setores.
- Trocar o driver de uma impressora compartilhada afeta todos os clientes que a usam.
