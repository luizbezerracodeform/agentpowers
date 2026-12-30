# Validação

## Verificações locais

- `bash .claude/hooks/proteger-operacoes-git.test.sh` verifica commits na main e em branch de trabalho, chamadas compostas de commit, operações somente leitura, push e ações sensíveis.
- `bash .claude/hooks/proteger-operacoes-git-entrada-invalida.test.sh` verifica entrada inválida.
- `python3 .claude/scripts/validar-workflow.py` valida a estrutura do pacote e requer PyYAML.
- `bash .claude/scripts/executar-testes-com-lock.test.sh` verifica aquisição, liberação e preservação do código de saída.

## Piloto no repositório de destino

Confirme a ativação de skills e agentes, o comportamento de somente leitura em estudo, os comandos reais de teste e as permissões de publicação. Verifique a disputa pelo lock se houver worktrees com recursos compartilhados. Compare tempo, retrabalho, evidências e consumo antes de adotar o fluxo no time.
