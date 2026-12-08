// The state of the plan, read from the Backlog.md files in backlog/, for AI agents and the terminal.
// No dependencies. Changes nothing.
//
//   node scripts/board.mjs            the task in progress and its current sub-step, what is ready
//                                     to start, what is due, small, repeating or waiting, and the
//                                     day's focus blocks
//   node scripts/board.mjs overview   progress by stage, counts by status
//
// Tasks are changed with the `backlog` command line, never by this script.

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const folder = path.join(root, 'backlog');

// The settings of the Backlog Board plugin, so the terminal says what the board shows.
function readSettings() {
  try {
    const parsed = JSON.parse(fs.readFileSync(path.join(root, '.obsidian', 'plugins', 'backlog-board', 'data.json'), 'utf8'));
    return parsed && typeof parsed === 'object' ? parsed : {};
  } catch {
    return {};
  }
}

const settings = readSettings();
const text = (key, fallback) => (typeof settings[key] === 'string' ? settings[key].trim() : fallback);
const names = (value) => String(value || '').split(',').map((part) => part.trim()).filter(Boolean);
const same = (a, b) => String(a || '').trim().toLowerCase() === String(b || '').trim().toLowerCase();
const among = (list, value) => list.some((name) => same(name, value));

// The owner: the "You" of the settings. An empty one means every task is the owner's own.
const ME = text('me', '@bekzod');
const activeStatuses = names(text('activeStatuses', 'In Progress'));
const lockedStatuses = names(text('lockedStatuses', 'Locked'));
const waitingStatuses = names(text('blockedStatuses', ''));
const batchLabel = text('batchLabel', '');
const soonDays = Number.isFinite(Number(settings.dueSoonDays)) ? Number(settings.dueSoonDays) : 7;
const repeats = new Map();
for (const line of text('repeatLabels', '').split(/\r?\n/)) {
  const at = line.indexOf('=');
  const days = Math.round(Number(line.slice(at + 1)));
  if (at > 0 && days > 0) repeats.set(line.slice(0, at).trim().toLowerCase(), days);
}

function scalar(raw) {
  const value = raw.trim();
  if (/^'.*'$/.test(value)) return value.slice(1, -1).replace(/''/g, "'");
  if (/^".*"$/.test(value)) return value.slice(1, -1);
  return value;
}

// The YAML Backlog.md writes: scalars, quoted strings, folded/literal blocks, flow lists and block lists.
function yaml(source) {
  const out = {};
  const lines = source.split(/\r?\n/);
  for (let i = 0; i < lines.length; i += 1) {
    const match = /^([A-Za-z_]\w*):\s*(.*)$/.exec(lines[i]);
    if (!match) continue;
    const [, key, rest] = match;
    const trimmed = rest.trim();
    if (/^[>|][+-]?$/.test(trimmed)) {
      const parts = [];
      while (i + 1 < lines.length && (/^\s+\S/.test(lines[i + 1]) || lines[i + 1].trim() === '')) {
        const nextLine = lines[i + 1];
        if (!/^\s+/.test(nextLine) && nextLine.trim() !== '') break;
        i += 1;
        if (nextLine.trim()) parts.push(nextLine.trim());
      }
      out[key] = parts.join(' ');
    } else if (trimmed.startsWith('[')) {
      const inner = trimmed.slice(1, -1).trim();
      out[key] = inner ? inner.split(',').map(scalar) : [];
    } else if (!trimmed) {
      const list = [];
      while (i + 1 < lines.length && /^\s*-\s+/.test(lines[i + 1])) {
        list.push(scalar(lines[++i].replace(/^\s*-\s+/, '')));
      }
      out[key] = list;
    } else {
      out[key] = scalar(rest);
    }
  }
  return out;
}

function readNote(file) {
  const source = fs.readFileSync(file, 'utf8');
  const match = /^---\r?\n([\s\S]*?)\r?\n---/.exec(source);
  return { data: match ? yaml(match[1]) : {}, body: match ? source.slice(match[0].length) : source };
}

function marked(body, name) {
  const match = new RegExp(`<!--\\s*(?:SECTION:)?${name}:BEGIN\\s*-->([\\s\\S]*?)<!--\\s*(?:SECTION:)?${name}:END\\s*-->`).exec(body);
  return match ? match[1].trim() : '';
}

function checklist(source) {
  return [...source.matchAll(/^\s*-\s+\[([ xX])\]\s+(?:#(\d+)\s+)?(.*)$/gm)].map((m, i) => ({
    index: m[2] ? Number(m[2]) : i + 1,
    done: m[1] !== ' ',
    text: m[3].trim(),
  }));
}

function list(dir) {
  const full = path.join(folder, dir);
  return fs.existsSync(full) ? fs.readdirSync(full).filter((name) => name.endsWith('.md')).map((name) => path.join(full, name)) : [];
}

// Days: "2026-12-24" as a count of days, to compare and to add.
const two = (number) => String(number).padStart(2, '0');
const dayText = (date) => `${date.getFullYear()}-${two(date.getMonth() + 1)}-${two(date.getDate())}`;
function dayNumber(day) {
  const match = /^(\d{4})-(\d{2})-(\d{2})/.exec(String(day || ''));
  return match ? Math.round(Date.UTC(Number(match[1]), Number(match[2]) - 1, Number(match[3])) / 86400000) : null;
}
function daysBetween(from, to) {
  const a = dayNumber(from);
  const b = dayNumber(to);
  return a == null || b == null ? null : b - a;
}

if (!fs.existsSync(folder)) {
  console.log('No backlog/ folder here.');
  process.exit(1);
}

const config = yaml(fs.readFileSync(path.join(folder, 'config.yml'), 'utf8'));
const statuses = config.statuses && config.statuses.length ? config.statuses : ['To Do', 'In Progress', 'Done'];
const finalStatus = statuses[statuses.length - 1];
const initialStatus = config.default_status || statuses[0];

const milestones = new Map();
for (const file of list('milestones')) {
  const { data } = readNote(file);
  milestones.set(String(data.id || '').toLowerCase(), String(data.title || path.basename(file)));
}

const tasks = [...list('tasks'), ...list('completed')].map((file) => {
  const { data, body } = readNote(file);
  return {
    id: String(data.id || '').toUpperCase(),
    title: String(data.title || path.basename(file, '.md')),
    status: file.includes(`${path.sep}completed${path.sep}`) ? finalStatus : String(data.status || ''),
    assignee: data.assignee || [],
    labels: (data.labels || []).map(String),
    due: String(data.due_date || '').slice(0, 10),
    updated: String(data.updated_date || data.created_date || '').slice(0, 10),
    deps: (data.dependencies || []).map((id) => String(id).toUpperCase()),
    milestone: milestones.get(String(data.milestone || '').toLowerCase()) || '',
    ordinal: Number.isFinite(Number(data.ordinal)) ? Number(data.ordinal) : Infinity,
    ac: checklist(marked(body, 'AC')),
    notes: marked(body, 'NOTES'),
  };
});
tasks.sort((a, b) => a.ordinal - b.ordinal || a.id.localeCompare(b.id, undefined, { numeric: true }));

const byId = new Map(tasks.map((task) => [task.id, task]));
const isDone = (task) => task.status === finalStatus;
const isActive = (task) => among(activeStatuses, task.status);
const isLocked = (task) => among(lockedStatuses, task.status);
const isWaiting = (task) => among(waitingStatuses, task.status);
const unmet = (task) => task.deps.filter((id) => !byId.has(id) || !isDone(byId.get(id)));
const label = (id) => {
  const task = byId.get(id);
  if (!task) return id;
  const first = /^(\S+)\s/.exec(task.title);
  return first && /\d/.test(first[1]) ? first[1] : task.title;
};
const waits = (task) => {
  const open = unmet(task);
  const shown = open.slice(0, 4).map(label).join(', ');
  return open.length > 4 ? `${shown} +${open.length - 4}` : shown;
};
const mine = (task) => Boolean(ME) && task.assignee.includes(ME);
const onlyMine = (task) => mine(task) && task.assignee.length === 1;

// Attention and the day: small tasks, repeating tasks, what is due.
const today = dayText(new Date());
const isSmall = (task) => Boolean(batchLabel) && among(task.labels, batchLabel);
const repeatLabel = (task) => task.labels.find((name) => repeats.has(name.trim().toLowerCase())) || '';
const isRepeating = (task) => Boolean(repeatLabel(task));
// A repeating task is due again when its days have passed since the last tick ("✓") in its log.
const repeatDue = (task) => {
  if (!isRepeating(task) || isDone(task) || isLocked(task)) return false;
  let last = '';
  for (const line of task.notes.split(/\r?\n/)) {
    const match = /(\d{4}-\d{2}-\d{2}).*✓/.exec(line);
    if (match && match[1] > last) last = match[1];
  }
  return !last || daysBetween(last, today) >= repeats.get(repeatLabel(task).trim().toLowerCase());
};
const dueWord = (task) => {
  const left = daysBetween(today, task.due);
  if (left < 0) return `${-left}d late`;
  if (left === 0) return 'today';
  return `in ${left}d`;
};

if ((process.argv[2] || 'now') === 'overview') {
  const counted = tasks.filter((task) => !isRepeating(task));
  const count = (group) => `${group.filter(isDone).length}/${group.length}`;
  console.log(`Total: ${count(counted)} done`);
  console.log(`By status: ${statuses.map((status) => `${status} ${tasks.filter((task) => task.status === status).length}`).join(' · ')}`);
  const stages = new Map();
  for (const task of counted) {
    const stage = task.milestone || 'No milestone';
    if (!stages.has(stage)) stages.set(stage, []);
    stages.get(stage).push(task);
  }
  if (stages.size > 0) {
    console.log('By stage:');
    for (const [stage, group] of stages) console.log(`  ${stage}: ${count(group)}${group.every(isLocked) ? ' (locked)' : ''}`);
  }
  if (ME) {
    const open = tasks.filter((task) => mine(task) && !isDone(task) && !isLocked(task));
    console.log(`For ${ME}: ${open.length} open, ${open.filter((task) => !unmet(task).length).length} of them ready`);
  }
  process.exit(0);
}

const active = tasks.filter(isActive);
if (!active.length) console.log('In progress: nothing.');
for (const task of active) {
  const current = task.ac.find((item) => !item.done);
  console.log(`In progress: ${task.id} ${task.title}${task.milestone ? ` (${task.milestone})` : ''}${task.due ? ` · due ${dueWord(task)}` : ''}`);
  console.log(`  sub-steps ${task.ac.filter((item) => item.done).length}/${task.ac.length}${current ? ` · current #${current.index}: ${current.text}` : task.ac.length ? ' · all ticked: close the step' : ' · none yet: plan them'}`);
  const log = task.notes.split(/\r?\n/).filter((line) => line.trim()).slice(-4);
  const cut = (line) => (line.length > 160 ? `${line.slice(0, 159)}…` : line);
  if (log.length) console.log(`  log, last lines:\n${log.map((line) => `    ${cut(line)}`).join('\n')}`);
}
const startable = (task) => task.status === initialStatus && !unmet(task).length;
const ready = tasks.filter((task) => startable(task) && !onlyMine(task) && !isSmall(task) && !isRepeating(task));
console.log(`Ready to start: ${ready.map((task) => `${label(task.id)} (${task.id})`).join(', ') || 'nothing'}`);
if (ME) {
  const open = tasks.filter((task) => mine(task) && !isDone(task) && !isLocked(task) && !isActive(task) && !isRepeating(task));
  const openReady = open.filter((task) => !unmet(task).length);
  console.log(`Waiting for ${ME}, ready now (${openReady.length}): ${openReady.map((task) => label(task.id)).join(' · ') || 'nothing'}`);
  const later = open.filter((task) => unmet(task).length);
  if (later.length) console.log(`Waiting for ${ME}, later (${later.length}): ${later.map((task) => `${label(task.id)} [waits: ${waits(task)}]`).join(' · ')}`);
}

// What is due, small, repeating or waiting: each a line, and only when there is something to say.
const due = tasks
  .filter((task) => task.due && !isDone(task) && daysBetween(today, task.due) != null && daysBetween(today, task.due) <= soonDays)
  .sort((a, b) => (a.due < b.due ? -1 : a.due > b.due ? 1 : 0));
if (due.length) console.log(`Due soon (${due.length}): ${due.map((task) => `${task.title} (${task.id}) ${dueWord(task)}`).join(' · ')}`);
const small = tasks.filter((task) => isSmall(task) && startable(task) && !isRepeating(task));
if (small.length) console.log(`Small ones, for one block (${small.length}): ${small.map((task) => `${task.title} (${task.id})`).join(' · ')}`);
const again = tasks.filter((task) => !isActive(task) && repeatDue(task));
if (again.length) console.log(`Repeating, due again (${again.length}): ${again.map((task) => `${task.title} (${task.id}) [${repeatLabel(task)}]`).join(' · ')}`);
const waiting = tasks.filter(isWaiting);
if (waiting.length) {
  const since = (task) => {
    const days = daysBetween(task.updated, today);
    return days > 0 ? ` ${days}d` : '';
  };
  console.log(`Waiting for someone (${waiting.length}): ${waiting.map((task) => `${task.title} (${task.id})${since(task)}`).join(' · ')}`);
}

// The hour, and the focus blocks of today and of the last seven days, from backlog/focus-log.md.
const peak = text('peakHours', '');
if (peak) {
  const hour = new Date().getHours();
  const inside = peak.split(',').some((part) => {
    const match = /^\s*(\d{1,2})(?::00)?\s*[-–]\s*(\d{1,2})(?::00)?\s*$/.exec(part);
    return match && hour >= Number(match[1]) && hour < Number(match[2]);
  });
  console.log(`Hour ${two(hour)}:00, peak hours ${peak}: ${inside ? 'inside, the time for the one hard thing' : 'outside, the time for small, waiting and repeating things'}`);
}
const focusFile = path.join(folder, 'focus-log.md');
if (fs.existsSync(focusFile)) {
  const rows = [];
  for (const line of fs.readFileSync(focusFile, 'utf8').split(/\r?\n/)) {
    const cells = line.trim().replace(/^\||\|$/g, '').split('|').map((cell) => cell.trim());
    if (line.trim().startsWith('|') && cells.length >= 6 && dayNumber(cells[0]) != null) {
      rows.push({ day: cells[0].slice(0, 10), minutes: Number(cells[2]) || 0, rating: Number(cells[4]), switched: cells[4] === '⇄' });
    }
  }
  const say = (name, group) => {
    const blocks = group.filter((row) => !row.switched && row.minutes > 0);
    const rated = blocks.filter((row) => row.rating >= 1 && row.rating <= 5);
    const minutes = blocks.reduce((sum, row) => sum + row.minutes, 0);
    const attention = rated.length ? `, attention ${(rated.reduce((sum, row) => sum + row.rating, 0) / rated.length).toFixed(1)}/5` : '';
    return `${name}: ${blocks.length} blocks, ${minutes} min${attention}, ${group.filter((row) => row.switched).length} switches`;
  };
  const week = rows.filter((row) => daysBetween(row.day, today) >= 0 && daysBetween(row.day, today) < 7);
  if (rows.length) console.log(`Focus — ${say('today', rows.filter((row) => row.day === today))} · ${say('last 7 days', week)}`);
}
