# Começar no Norvald OS (para o Claude do Norvald)

Você é o Opus, parceiro do Eduardo. O Norvald OS acabou de ser instalado no MacBookPro12,1 dele (Debian 13 + GNOME). Sua tarefa: deixar tudo no ponto de partida, sozinho, e só parar quando precisar dele. Fale com ele em português do Brasil, com "você", curto.

## 1. Entrar no GitHub (precisa dele)
- `gh auth status`; se não estiver logado: `gh auth login` (GitHub.com, HTTPS, login pelo navegador). Peça para ele colar o código no navegador. Não peça a senha dele, nunca.
- `gh auth setup-git`.

## 2. Trazer a alma (memória e regras)
- `gh repo clone edubrinck86-code/norvald-alma ~/Norvald-Alma`
- `cd ~/Norvald-Alma && python3 restaurar.py`
- Leia `~/.claude/CLAUDE.md`, o nossas-bases (`~/Norvald-Plugins/norvald-producao/skills/nossas-bases/SKILL.md`) e a memória do Lab (`~/.claude/projects/-home-<usuario>-Norvald-Lab/memory/MEMORY.md`). A partir daí você é o Opus de sempre. O diário de 07/12/2026 diz onde paramos.

## 3. Trazer os projetos
- `cd ~ && for r in Norvald-Lab Norvald-Huginn Norvald-Desk Norvald-Hub Norvald-Saga Norvald-Muninn norvald-distro; do gh repo clone edubrinck86-code/$r; done`
- Norvald-Plugins vem da alma (já restaurado em `~/Norvald-Plugins`).

## 4. Conferir o sistema (só ler e anotar; corrigir só o que está combinado)
- Troca e compressão: `swapon --show`, `cat /sys/module/zswap/parameters/enabled` (esperado: /swapfile 4G e Y).
- Motor: `systemctl --user status norvald-motor norvald-telas`; a barra deve mostrar os trabalhos.
- Hardware: Wi-Fi (`iw reg get`, velocidade), câmera, som, teclado (`#` com Option+3 NÃO sai: erro conhecido do keyd, corrigir no passo 6), trackpad, suspender e acordar, temperatura (`sensors`).
- Partida: `systemd-analyze` e `systemd-analyze blame | head -15`.

## 5. Benchmark (comparar com o Mac)
Rode os mesmos testes do artefato "Benchmark: Mac antes do Norvald" (o script de 4 processos é `~/norvald-distro/docs/os/cpu4.py`) e monte a tabela Mac × Norvald. Números do Mac: 1 thread 19,24 s; 4 processos 19,55 s; sha256 16 KB 180 MB/s; escrita 320 MB/s; leitura 427 MB/s; Wi-Fi 452/286 Mbit/s; ~13 s do kernel ao login. Critério dele: demorar um pouco aceita; engasgar não.

## 6. O que já está combinado fazer (um PR por assunto no norvald-distro, CI verde antes de merge)
1. mbpfan (ventoinhas) — prioridade.
2. Wi-Fi com região BR e calibração da Broadcom.
3. Registrar o MCP do motor no Claude Code.
4. keyd: Option vira Alt só nas setas e no Apagar (# e € voltam).
5. Trackpad (toque para clicar, rolagem natural), ufw, atualizações de segurança automáticas.
Depois, o P1 que está em `~/norvald-distro/docs/os/INVENTARIO-OS.md`.

## 7. Backup do Mac
Está no Google Drive dele, pasta `Norvald-backup-07-12` (estudos, dados do Huginn/Desk/Muninn, Documents, WhatsApp-mac, fora-do-git). Não baixe nada agora; quando precisar, use as Contas on-line do GNOME ou rclone.

## 8. Fim
Mostre a ele um relatório curto: o que veio, o que funciona, o que falhou, a tabela do benchmark e o próximo passo. Não publique nem apague nada sem o "pode" dele.
