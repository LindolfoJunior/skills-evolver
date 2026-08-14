Register-ArgumentCompleter -Native -CommandName document-lab -ScriptBlock {
    param($wordToComplete, $commandAst, $cursorPosition)

    $tokens = @(
        'doctor', 'inspect', 'render', 'test', 'python', 'test-python', 'validate-python', 'run',
        '--help', '--version', '--json', '--output', '--executor', '--profile', '--render',
        '--workspace', '--timeout', '--runner', '--capability',
        'auto', 'docker', 'local', 'pytest', 'unittest', 'python', 'documents'
    )

    $tokens |
        Where-Object { $_ -like "$wordToComplete*" } |
        ForEach-Object {
            [System.Management.Automation.CompletionResult]::new(
                $_,
                $_,
                [System.Management.Automation.CompletionResultType]::ParameterValue,
                $_
            )
        }
}
