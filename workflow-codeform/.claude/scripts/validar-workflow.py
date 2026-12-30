#!/usr/bin/env python3
"""Validação estrutural local; não chama Claude nem GitHub."""
from pathlib import Path
import json
import re
import sys
import yaml

root = Path(__file__).resolve().parents[2]

def metadata(path):
    parts = path.read_text(encoding="utf-8").split("---", 2)
    assert len(parts) == 3 and not parts[0].strip(), f"Frontmatter ausente: {path}"
    data = yaml.safe_load(parts[1])
    assert isinstance(data, dict) and data.get("description"), path
    return data

def main():
    skills = sorted((root / ".claude/skills").glob("*/SKILL.md"))
    assert {p.parent.name for p in skills} == {
        "abrir-issue", "atualizar-documentacao", "auditar-seguranca",
        "diagnosticar-bug", "dividir-trabalho", "escolher-proximo-passo",
        "estudar-com-perguntas", "explorar-solucoes", "implementar-com-testes",
        "investigar-codigo", "planejar-mudanca", "preparar-entrega",
        "revisar-mudanca", "revisar-pr", "simplificar-solucao",
        "validar-fluxo-do-usuario",
    }
    manual = {"abrir-issue", "estudar-com-perguntas", "preparar-entrega", "revisar-pr"}
    for path in skills:
        data = metadata(path)
        assert data["name"] == path.parent.name, path
        assert re.fullmatch(r"[a-z0-9-]+", data["name"]), path
        assert (data.get("disable-model-invocation") is True) == (data["name"] in manual), path
    agents = sorted((root / ".claude/agents").glob("*.md"))
    readonly = {"leitor-de-codigo", "revisor-de-mudancas", "auditor-de-seguranca"}
    assert {p.stem for p in agents} == readonly | {"validador-de-fluxos"}
    for path in agents:
        data = metadata(path)
        assert data["name"] == path.stem, path
        if path.stem in readonly:
            assert data["tools"] == "Read, Grep, Glob", path
            assert data["permissionMode"] == "plan", path
        else:
            assert set(data["tools"].split(", ")) == {"Read", "Grep", "Glob", "Bash", "Write", "Edit"}, path
        assert data["model"] == ("haiku" if path.stem == "leitor-de-codigo" else "sonnet"), path
    assert (root / ".claude/scripts/executar-testes-com-lock.sh").is_file()
    haiku = metadata(root / ".claude/agents/leitor-de-codigo.md")
    assert haiku["model"] == "haiku" and haiku["effort"] == "low"
    commands = sorted((root / ".claude/commands").rglob("*.md"))
    for path in commands:
        data = metadata(path)
        assert data["disable-model-invocation"] is True, path
        for target in re.findall(r"`(\.claude/skills/[^\s`]+/SKILL\.md)`", path.read_text()):
            assert (root / target).is_file(), target
    config = json.loads((root / ".claude/settings.json").read_text())
    assert config["hooks"]["PreToolUse"][0]["matcher"] == "Bash"
    assert (root / ".claude/hooks/proteger-operacoes-git.sh").is_file()
    assert not (root / ".claude/skills/codeform/methodology.md").exists()
    assert not (root / ".claude/codeform-CLAUDE.md").exists()
    print(f"OK: {len(skills)} skills, {len(agents)} agentes e {len(commands)} comandos; frontmatter e configuração consistentes.")

if __name__ == "__main__":
    try:
        main()
    except (AssertionError, KeyError, ValueError) as error:
        print(f"FALHA: {error}", file=sys.stderr)
        sys.exit(1)
