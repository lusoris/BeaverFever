import { moveLogs } from './transfer.mjs';

const byId = id => document.getElementById(id);
const slider = byId('move');

function transfer() {
  const count = slider.valueAsNumber;
  const { upstream, downstream } = moveLogs(count);
  byId('up').textContent = upstream;
  byId('down').textContent = downstream;
  byId('quantity').textContent = count;
  byId('fill').style.width = upstream + '%';
  byId('result').textContent = `${upstream} + ${downstream} = ${upstream + downstream} logs in storage`;
}

slider.addEventListener('input', transfer);
transfer();

async function roadmap() {
  const response = await fetch('plan.json');
  if (!response.ok) throw new Error('Plan unavailable');
  const plan = await response.json();
  const phases = new Map();
  for (const [id, task] of Object.entries(plan)) {
    if (!phases.has(task.phase)) {
      const row = document.createElement('details');
      const heading = document.createElement('summary');
      heading.textContent = task.phaseTitle;
      const list = document.createElement('ul');
      row.append(heading, list);
      byId('phases').append(row);
      phases.set(task.phase, list);
    }
    const link = document.createElement('a');
    link.href = 'https://github.com/lusoris/BeaverFever/issues/' + task.issue;
    link.textContent = id + ' · ' + task.title;
    const item = document.createElement('li');
    item.append(link);
    phases.get(task.phase).append(item);
  }
}

roadmap().catch(() => {
  byId('phases').textContent = 'The work list could not load. Open the GitHub milestones below.';
});
