# Legacy Stop hook disabled. Learning review occurs in the task turn itself.
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$null = [Console]::In.ReadToEnd()
exit 0
