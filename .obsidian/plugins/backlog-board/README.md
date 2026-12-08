# Backlog Board

An Obsidian view over [Backlog.md](https://github.com/MrLesk/Backlog.md) task files: what is being
worked on now, a board, the plan by milestone, a searchable list, documents and decisions, and
statistics. It reads and writes the same Markdown files as the `backlog` command line and its web
board, so all three can be used side by side.

It is generic: nothing in it belongs to one project. The folder, the statuses, the names shown and
the language come from the settings and from the project's own `config.yml`.

## Views

| Tab | Shows |
| --- | --- |
| Now | Each task in an active status (default `In Progress`): its current sub-step, day/task action buttons, and "Work with the agent". With nothing active: the tasks ready to start (with action buttons) and the ones waiting. With the settings of "Attention and the day": a capture line, what is due soon, the small tasks as one block, the repeating ones due again, what waits for someone, and focus blocks. |
| Board | One column per status, in the order of `config.yml`. Drag a card to another column to change its status; drop it on a card to put it just above that card. Ctrl, Cmd or Shift and a click picks several cards, which move together. The last column (Done) can be folded. |
| Plan | Milestones in order with their progress, each with its tasks in plan order. |
| List | Every task, with a search and filters by status, milestone, priority and label. |
| Docs | The project's documentation, its decisions (also from extra folders, such as ADRs), and the drafts, which can be made into tasks. |
| Statistics | What is done, of what is not locked, overall and by milestone. With focus blocks: your numbers from the focus log. Where work is done by hand: what was finished, by day. |

"+ New task" in the header (or the command "Backlog Board: New task") opens a form: title, status,
milestone, priority, labels, assignee, due date, what it waits for, description and sub-steps. The
project's Definition of Done defaults are added to every new task.

Clicking a task opens its page:

- status, priority, milestone, labels, assignee, dates;
- action buttons, **Work with the agent**, Edit, Open file, Archive;
- what it waits for and what waits for it;
- the description;
- sub-steps: tick, add, edit, remove;
- the work log, with a line to add to it;
- **work files and links**: files of the vault or web links (a Google Doc, for instance) attached
  to the task;
- **linked notes**: every note that links to the task, and "+ New note" to write one;
- the Definition of Done, the summary and the comments.

## Attention and the day (0.5)

For a plan that a person works through by hand (a personal plan, a thesis, a job search) rather
than a code project driven by an agent. Everything here is off until set, so a board without these
settings looks as it did. `npx github:obidovbek/backlog-starter . --plan` sets them all up.

The idea behind them: conscious attention does one thing at a time and holds about four things, a
switch between tasks costs time, waiting for someone is not work, and the hours of a day are not
equal. People share that architecture and differ in the numbers, so the board measures them.

| What | Setting | On the board |
| --- | --- | --- |
| Nothing kept in the head | A line to write things down | A line on top of Now (and the command "Backlog Board: Write it down"): type, Enter, and it is a task; the board stays where it was. `#label` adds a label, `!24.12` (or `!24.12.2026`, `!2026-12-24`, `!+3`) a due day. |
| One thing at a time | Tasks in progress at once | With `1`, starting a second task asks first, and on a yes puts the current one back. Beside a task in progress, the rest of Now is one folded line. |
| Work done by hand | Buttons for work done by hand | Start, Finish, To waiting and Later on Now and on a task's page; a sub-step is ticked with one button. |
| Small things together | Label of small tasks | Tasks with this label are not offered one by one: Now lists them as one block, each with a tick box that finishes it. |
| Waiting is not work | Blocked statuses | "To waiting" moves a task to the first blocked status; Now lists what waits, and for how many days. |
| Habits | Repeating tasks | `har-kuni = 1`, one per line: a task with the label comes back that many days after its last tick. Ticking writes `✓` to its work log; it is never finished and never counted. |
| Real dates | Days ahead that count as due soon | Tasks with a `due_date` within these days are listed first in Now, the late ones in red; a card shows its due day. |
| Deep work | Minutes of a focus block | A task in progress gets "Focus block". While it runs, Now shows that task and a timer, nothing else. At its end one question: how was the attention, 1–5. |
| The fresh hours | Peak hours | `9-12`: within them Now offers the tasks that need a whole block first; outside them, the small and the repeating ones. |
| Many areas | Open groups shown in Plan | How many open milestones the Plan tab unfolds (3 by default; a personal plan has more areas open at once). |

Each rated block is a row in `<folder>/focus-log.md` (day, start, minutes, planned, rating, task),
and a line in the task's work log. Leaving a task in progress for another is logged there too, as a
row marked `⇄`. Statistics reads the log back as **Your numbers**: blocks, hours, the average
rating, blocks and switches a day, and two small tables — by hour of the day and by block length.
The best hours are named once eight blocks have been rated. The log is a plain Markdown table, so
it can be read, corrected or charted anywhere.

## Working with an AI (Agent panel & ACP)

The board includes its own **Agent** view (`Backlog Board: Open agent panel`, or `Backlog Board: Work layout` to open the board and agent side by side). It talks to any AI agent that speaks the **Agent Client Protocol (ACP)** over JSON-RPC 2.0 on stdin/stdout — no extra npm dependencies are required in the plugin.

- **Agents setting** (one per line, `Name = command`):
  ```
  Claude Code = npx -y @agentclientprotocol/claude-agent-acp@0.109.0
  Gemini CLI = gemini --acp | file
  Codex = npx -y @agentclientprotocol/codex-acp | file
  ```
  Add `| file` for agents without slash commands so they are told to follow `<commandsFolder>/<command>.md`.
- **Targets** (`Where the text goes`):
  - **Agent panel** (default): opens the built-in ACP panel beside the board, streams the agent's words and tool calls, and asks one-time `Allow` / `Reject` for permission requests (`allow_always` is never surfaced as a shortcut). Each agent keeps its own session while Obsidian is open; switching agents in the panel's picker preserves each conversation.
  - **Terminal (Termy)**, **Claudian chat**, or **Copy**: alternative targets if you prefer an external terminal plugin, Claudian, or the clipboard.
- **Notifications** (0.4.0): while Obsidian is not in front, a system notification says when the agent in the panel has finished, stopped with an error, or asks for permission; clicking it brings the panel back. A setting turns it off.
- **Action buttons**: configure `Day actions`, `Active task actions`, and `Ready task actions` as `Label = command [args]` (supporting `{id}`, `{step}`, `{title}`, `{path}`). "Work with the agent" uses the `Text sent to the AI` template.

## What it writes

Only through the Backlog.md format, editing the lines concerned and nothing else:

- a task's `status`, `ordinal`, `title`, `milestone`, `priority`, `labels`, `assignee`, `due_date`,
  `dependencies`, `references` and `updated_date`;
- its sub-steps and Definition of Done items, its description and its work log;
- a new task file in `tasks/`, numbered after every task, archived ones included;
- a draft made into a task (new id, moved to `tasks/`), and a task moved to `archive/tasks/`;
- a new note, in the notes folder, that links to its task;
- with focus blocks on, a row per block in `focus-log.md` in the Backlog.md folder.

## Install in another vault

1. The project needs a Backlog.md folder: run `backlog init` in the vault, or point the plugin
   at an existing folder.
2. Copy this folder (`manifest.json`, `main.js`, `styles.css`, this README) to
   `<vault>/.obsidian/plugins/backlog-board/`. Do not copy `data.json`, which holds this vault's
   settings.
3. In Obsidian: Settings → Community plugins → reload the list → turn on **Backlog Board**.
4. Open it from the ribbon icon or the command "Backlog Board: Open the board".
5. In Settings → Backlog Board, set the folder if it is not `backlog`, and the language.

## Settings

| Setting | Default | Meaning |
| --- | --- | --- |
| Backlog folder | `backlog` | The Backlog.md folder inside the vault |
| Language | English | Words of the interface: English or O'zbekcha (Uzbek wording is a draft, to be corrected by a native speaker) |
| Tab to open with | Now | The tab a new board opens on |
| Active statuses | `In Progress` | Comma-separated; their tasks fill the Now tab; Start moves a task to the first |
| Blocked statuses | `Blocked` | Comma-separated; their tasks are listed under Waiting |
| Locked statuses | empty | Comma-separated; tasks waiting for a gate: never ready, never in "Waiting for you" |
| You | empty | Your assignee name, e.g. `@bekzod`; your open tasks are listed under "Waiting for you" in Now and Statistics |
| Folded columns | empty | Comma-separated statuses folded on the board until opened; empty folds only the last column (see below) |
| Collapse the last column | on | Folds Done on the board when "Folded columns" is empty |
| Show labels on cards | on | Labels on the board's cards; they are always in the detail and the List filter |
| Lines of the work log | 8 | How much of the log the Now tab shows |
| Names shown | empty | `Original = Shown`, one per line, for statuses and priorities; files keep the original |
| Notes folder | `notes` | Where "+ New note" puts a note linked to a task |
| Plain-words folder | `backlog/plain` | One file per task (`task-12.md`) with a line per sub-step, `#1 what it means in plain words`; a sub-step that has a line gets a "?" that shows it on hover or click |
| More decision folders | empty | Comma-separated folders listed with the decisions, e.g. `docs/decisions` |
| Agents | `Claude Code = npx -y @agentclientprotocol/claude-agent-acp@0.109.0` (for ACP panel) or `Claude Code = claude` (for terminal) | One per line: `Name = command` (add `\| file` for agents without slash commands) |
| Agent | first in list | Active agent used by buttons and the Agent panel |
| Where the text goes | `Agent panel` | `Agent panel` (ACP), `Terminal (Termy)`, `Claudian chat`, or `Copy` |
| Ask before sending to the terminal | on | Confirms before typing into a Termy terminal |
| Commands folder | `.claude/commands` | Folder of command `.md` files for agents marked `\| file` |
| Day / Active / Ready actions | empty | `Label = command [args]` buttons shown in Now and on task pages |
| Text sent to the AI | a short template | Fills in `{id}`, `{title}`, `{path}`, `{current}` and `{goal}` |
| A line to write things down | off | A line on top of Now that writes a task down without opening it |
| Buttons for work done by hand | off | Start, Finish, To waiting and Later; "Finished" by day in Statistics |
| Tasks in progress at once | `0` (no limit) | With `1`, starting another task asks, and puts the current one back |
| Label of small tasks | empty | e.g. `mayda`; its tasks are listed together, as one block |
| Repeating tasks | empty | `label = days`, one per line, e.g. `har-kuni = 1` |
| Days ahead that count as due soon | `7` | Which due days Now lists |
| Minutes of a focus block | `0` (off) | e.g. `50`; turns on focus blocks and the focus log |
| Peak hours | empty | e.g. `9-12, 16-18`; what Now offers first depends on the hour |
| Open groups shown in Plan | `3` | The other open milestones are folded into one line |

## Changing it

One file, no build step: edit `main.js` or `styles.css`, then reload Obsidian
(command "Reload app without saving"). The functions that read and edit files are exported as
`BacklogBoardPlugin.helpers` so they can be tested outside Obsidian. A new interface language is
one more table in `STRINGS`.
