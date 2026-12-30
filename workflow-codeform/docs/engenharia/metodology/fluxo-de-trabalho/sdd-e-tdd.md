# SDD e TDD na medida do risco

<small class="doc-updated">Última atualização: 2026-12-30</small>

SDD significa que critérios observáveis guiam o trabalho, não que toda tarefa exige documentos. Uma demanda leve pode ter uma frase de aceite; uma decisão crítica precisa de especificação e critérios explícitos.

TDD protege comportamento isolável e correções de bugs: escreva um teste que falhe pela razão esperada, implemente o mínimo, rode novamente e refatore. Use uma fatia vertical por vez, interfaces públicas e asserções do resultado. Preserve a cobertura de 100% das linhas e branches da lógica isolável nova/tocada. Não enfraqueça testes existentes; alterações nesses testes exigem decisão. Não force testes artificiais em UI visual ou documentação: escolha evidência apropriada.

![Ciclo de TDD](tdd-animacao.svg)

Testes focados e sequenciais durante implementação, usando o lock compartilhado via .claude/scripts/executar-testes-com-lock.sh. Suíte completa durante validação de entrega/CI, com autorização para verificações pesadas. Confirme os comandos do projeto e [guia de testes](../../../../.claude/references/execucao-de-testes.md). Check após a última edição, sem declarar sucesso se não executou. Em lógica crítica, avaliar mutação escopada e integração segura.
