# Migração para o Agentpowers v3

1. Compare os arquivos antes de copiar. Mescle o contrato e os hooks com as configurações do repositório.
2. Preserve instruções locais sobre serviços, dados, ambientes, CI, branches e permissões. Mantenha essas regras no repositório que elas protegem.
3. Confira se há comandos, agentes ou skills com nomes iguais. Para iniciativas em andamento, mantenha os documentos e permita que o desenvolvedor escolha o fluxo de trabalho.
4. Valide os hooks e o lock localmente. Abra uma sessão nova do Claude Code para conferir as skills e os agentes.
5. Antes de adoção no time, teste uma tarefa leve, uma sessão de estudo e uma mudança que exija revisão independente.

Os nomes das skills de projeto agora estão em pt-BR. Use a tabela do [README](README.md#organização) para atualizar atalhos e referências locais. Em uma instalação existente, remova as pastas com os nomes anteriores depois de incorporar eventuais ajustes locais às pastas renomeadas.

Ao atualizar uma instalação, ajuste também o caminho do hook em `.claude/settings.json` e as chamadas locais aos scripts. Confira os nomes atuais dos agentes na tabela do [README](README.md#agentes) e os comandos no [guia de validação](VALIDACAO.md).
