import { readFileSync } from 'node:fs';
import assert from 'node:assert/strict';
const catalog = JSON.parse(readFileSync(new URL('./equipes.json', import.meta.url), 'utf8'));
assert.equal(catalog.schema, 'wmk-catalog-v1');
const ids = new Set(catalog.agents.map(a => a.id));
assert.equal(ids.size, catalog.agents.length);
for (const a of catalog.agents) assert.ok(a.id && a.name && a.role);
for (const team of catalog.teams) {
  assert.ok(team.members.length > 0);
  assert.equal(new Set(team.members).size, team.members.length);
  for (const id of team.members) assert.ok(ids.has(id), 'Agente inexistente: ' + id);
}
for (const key of ['automaticPublish','automaticMerge']) assert.equal(catalog.policy[key], false);
for (const key of ['requireApprovalForWrites','requireApprovalForCommands','requireApprovalForNetwork']) assert.equal(catalog.policy[key], true);
for (const p of catalog.providers) assert.ok(new URL(p.baseUrl));
console.log('Catálogo WMK válido. Nenhum agente foi executado.');
