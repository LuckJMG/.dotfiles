# .dotfiles

Personal development environment configuration for Linux.

## Requirements
- [curl](https://curl.se/)
- [git](https://git-scm.com/)
- [zsh](https://www.zsh.org/)

## Tools
- **[Ghostty](https://ghostty.org/):** Fast, native, feature-rich terminal emulator. Main terminal on Linux.
- **[Neovim](https://neovim.io/):** Modern modal editor with [my config](https://github.com/LuckJMG/Neovim-Config).
- **[OpenCode](https://opencode.ai/):** Terminal coding agent. Configured for free models only.
- **[znap](https://github.com/marlonrichert/zsh-snap):** A fast plugin manager for zsh.
- **[zsh](https://www.zsh.org/):** Modern interactive shell.

### Zsh Plugins
- [Pure](https://github.com/sindresorhus/pure): Minimal, fast zsh prompt.
- [fast-syntax-highlighting](https://github.com/zdharma-continuum/fast-syntax-highlighting): Syntax highlighting.
- [fzf-tab](https://github.com/Aloxaf/fzf-tab): Completion with fzf integrated.
- [zsh-autosuggestions](https://github.com/zsh-users/zsh-autosuggestions): History-based suggestions.

### CLI
- [eza](https://github.com/eza-community/eza): Modern, maintained replacement for ls.
- [fzf](https://github.com/junegunn/fzf): General purpose CLI fuzzy finder.
- [lazygit](https://github.com/jesseduffield/lazygit): Simple terminal UI for git commands.
- [ripgrep](https://github.com/BurntSushi/ripgrep): Search tool like grep and The Silver Searcher.
- [stow](https://www.gnu.org/software/stow/): Organize software neatly under a single directory tree.
- [tealdeer](https://github.com/tealdeer-rs/tealdeer): Very fast implementation of tldr in Rust.
- [zoxide](https://github.com/ajeetdsouza/zoxide): A smarter cd command.

## Agent Instructions

`agents/AGENTS.md` sets the default behavior of every agent on this machine. It is based on these sources:

- [SimpleEnglish](https://github.com/AminBlg/SimpleEnglish): ASD-STE100 style for chat and for text that agents read.
- [Git Commit Best Practices](https://gist.github.com/luismts/495d982e8c5b1a0ced4a57cf3d93cf60): Commit practices.
- [Conventional Commits](https://www.conventionalcommits.org/): Default format for commit messages.
- [Conventional Branch](https://conventionalbranch.org/): Default format for branch names.

## Agent Skills

Skills live in `agents/skills/`. Run `link-agents` to link them into Claude, Antigravity, and OpenCode.

- `audit`: Scan code for one kind of problem, report, then apply the approved findings.
- `coding-practices`: Least-code, locality, comment, test, design, and debugging rules, based on [ponytail](https://github.com/DietrichGebert/ponytail), [Locality of Behaviour](https://htmx.org/essays/locality-of-behaviour/), [Don't Write Comments](https://www.youtube.com/watch?v=Bf7vDBBOBUA), and "The Pragmatic Programmer". `AGENTS.md` loads it for all code work.
- `diagram-design`: Choose and draw diagrams (flowchart, sequence, ER, C4, architecture, and more) as Mermaid (default) or draw.io files by the medium, with a draw.io file checker. Based on the draw.io documentation.
- `data-visualization`: Rules for charts, tables, slides, and dashboards that show data to an audience.
- `delegate`: Split work across subagents and choose the model and effort of each one.
- `document-writing`: Writing rules for finished documents such as reports, essays, and theses.
- `engaging-read`: Write a report of any topic that the reader understands on the first read, and build it as a PDF.
- `orthodox-cpp`: Write and review code in Orthodox C++, a minimal subset of C++.
- `project-docs`: Write project docs from [The Good Docs Project](https://gitlab.com/tgdp/templates) templates (git submodule).
- `skill-creator`: Create and review skills by the [Agent Skills](https://agentskills.io) specification, and decide between a skill and a command.
- `ux-design`: Rules for how software asks for attention: notifications, status, failure modes, and privacy, based on "Calm Technology".
- `ui-design`: Visual design rules for user interfaces, based on "Refactoring UI".

## Agent Commands

Commands live in `agents/commands/` and are linked into Claude and OpenCode. Run each one with its name after a slash.

- `analytical-report`: Write an analytical report that answers one question with data. It adds the data sections to `engaging-read`.
- `overengineering-audit`: Find over-engineered code, report what to cut, and apply the approved cuts.
- `refactor-audit`: Find structural and locality of behaviour problems, report them, and apply the approved fixes.
- `update-agentsmd`: Update an AGENTS.md so that it keeps only the context that the code does not show.

## Installation

Clone this repo on `$HOME/.dotfiles` and [nvim config](https://github.com/LuckJMG/Neovim-Config).

```
git clone https://github.com/LuckJMG/.dotfiles.git $HOME/.dotfiles
git clone https://github.com/LuckJMG/Neovim-Config.git $HOME/.config/nvim
```

Backup any configuration file that already exists (`.zshrc`, `.config/nvim`, and `.config/opencode`), then `cd` to the repository and `stow` the dotfiles to access the configuration.

```sh
cd $HOME/.dotfiles
stow .
```

Link the shared agent config. OpenCode and Claude read their instructions, skills, and commands from it.

```sh
link-agents
```

Don't forget to set `zsh` as your default shell and replace the current instance with it.

```sh
chsh -s "$(which zsh)"
exec zsh
```

## Project Structure
- `.config/ghostty/`, Ghostty terminal config (Nord theme, FiraCode Nerd Font).
- `.config/opencode/`, OpenCode config. `opencode.json` sets the free models and the subagents, `cli.json` sets the terminal keybinds.
- `.config/nvim/`, [my config](https://github.com/LuckJMG/Neovim-Config) of nvim.
- `agents/`, shared agent config (`AGENTS.md`, `skills/`, `commands/`) for Claude, Antigravity, and OpenCode. Not stowed. Run `link-agents` (alias for `lib/link-agents.sh`) to link it.
- `.gitconfig`, git configuration.
- `.zshrc`, zsh configuration.

**Note:** This is my personal setup. Feel free to fork and adapt it to your needs.
