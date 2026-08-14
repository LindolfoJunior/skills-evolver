_document_lab_completion() {
    local current previous commands
    COMPREPLY=()
    current="${COMP_WORDS[COMP_CWORD]}"
    previous="${COMP_WORDS[COMP_CWORD-1]}"
    commands="doctor inspect render test python test-python validate-python run"

    if [[ ${COMP_CWORD} -eq 1 ]]; then
        COMPREPLY=( $(compgen -W "${commands} --help --version --json" -- "${current}") )
        return 0
    fi

    case "${previous}" in
        --executor)
            COMPREPLY=( $(compgen -W "auto docker local" -- "${current}") )
            ;;
        --output|--profile)
            COMPREPLY=( $(compgen -f -- "${current}") )
            ;;
        *)
            COMPREPLY=( $(compgen -W "--help --output --executor --profile --render --workspace --timeout --runner --capability" -- "${current}") )
            ;;
    esac
}

complete -F _document_lab_completion document-lab
