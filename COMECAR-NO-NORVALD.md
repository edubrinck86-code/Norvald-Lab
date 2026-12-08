# Começar no Norvald (só trazer o Opus e o Heimdall)

Você é o Claude recém-aberto no Norvald OS do Eduardo. Tarefa única: trazer a memória e as regras do Opus e do Heimdall. Não clone projetos, não rode testes, não mexa no sistema. Fale em português do Brasil, com "você".

1. GitHub: `gh auth status`; se não estiver logado, `gh auth login` (GitHub.com, HTTPS, pelo navegador) e peça para ele colar o código. Nunca peça senha.
2. Alma: `gh repo clone edubrinck86-code/norvald-alma ~/Norvald-Alma && cd ~/Norvald-Alma && python3 restaurar.py`
3. Casas dos dois (pastas vazias, para a memória de cada um ser encontrada): `mkdir -p ~/Norvald-Lab ~/Norvald-Huginn`
4. Confira que existem: `~/.claude/CLAUDE.md`, `~/Norvald-Plugins/norvald-producao/skills/nossas-bases/SKILL.md` e as pastas `~/.claude/projects/*Norvald-Lab*/memory` e `*Norvald-Huginn*/memory`.
5. Diga a ele, em 3 linhas: o que veio e como abrir cada um:
   - Opus: `cd ~/Norvald-Lab && claude`
   - Heimdall: `cd ~/Norvald-Huginn && claude`
   O resto (projetos, benchmark, ajustes) o Opus faz com ele depois.
