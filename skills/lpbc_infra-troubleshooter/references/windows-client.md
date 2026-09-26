# Windows 11 Pro (Estação de trabalho)

Cobre problemas do lado do cliente: rede, entrada no domínio, GPO, perfil de usuário, performance.

## Informações mínimas para diagnosticar

- O problema é em uma máquina só ou em várias?
- A máquina está no domínio? Login é local ou de domínio?
- Quando começou — após alguma atualização, mudança de rede, ou GPO nova?

## Comandos de diagnóstico essenciais

```powershell
# Rede
ipconfig /all
Get-NetIPConfiguration
Get-NetAdapter | Select-Object Name, Status, LinkSpeed
Test-NetConnection -ComputerName <dc-ou-gateway> -InformationLevel Detailed

# Domínio / autenticação
dsregcmd /status          # estado de domain join / Azure AD join
nltest /sc_query:<dominio>
gpresult /r

# Performance / saúde geral
Get-Process | Sort-Object CPU -Descending | Select-Object -First 10
Get-EventLog -LogName System -EntryType Error -Newest 20
Get-Volume | Select-Object DriveLetter, SizeRemaining, Size
```

## Problemas comuns e correções

**Máquina não pega IP / sem conectividade de rede:**
1. `ipconfig /all` — confirme se há IP (mesmo que APIPA 169.254.x.x indica falha de DHCP).
2. `ipconfig /release` seguido de `ipconfig /renew`.
3. Se não resolver, verifique o lado do servidor (ver `domain-controller.md`, seção DHCP) e a infraestrutura de rede entre a máquina e o servidor (switch, VLAN — ver `mikrotik.md` se aplicável).
4. Driver de rede problemático: `Get-NetAdapter` para confirmar status "Up"; reinstalar/atualizar driver se "Disabled" ou com erro.

**Máquina não autentica no domínio / "trust relationship" quebrado:**
1. `nltest /sc_query:<dominio>` para testar o canal seguro.
2. Verifique conectividade DNS com o DC: `nslookup <dominio>` deve resolver para o(s) IP(s) do(s) DC(s).
3. Se o canal estiver quebrado, normalmente é necessário remover do domínio, reiniciar, e entrar novamente (ação que afeta perfis locais — confirme com o usuário antes).

**GPO não aplica / aplica errado:**
- Ver seção correspondente em `domain-controller.md` — o diagnóstico no cliente é `gpresult /r`, mas a causa normalmente está no lado do AD (OU, herança, filtro WMI/segurança).

**Performance lenta:**
1. Verifique uso de CPU/disco/memória primeiro (`Get-Process`, `Get-Volume`).
2. Verifique espaço em disco — menos de 10-15% livre causa lentidão significativa no Windows.
3. Verifique Event Viewer (System e Application) por erros recorrentes que possam indicar driver ou serviço com problema.

## Cuidados antes de alterar

- Remover uma máquina do domínio ou trocar a conta de logon pode afetar perfis locais e acesso a recursos — confirme com o usuário antes.
- Mudanças de rede (DNS estático, IP fixo) feitas localmente em uma máquina gerenciada por GPO podem ser revertidas automaticamente — prefira corrigir na origem (DHCP/GPO) quando possível.
