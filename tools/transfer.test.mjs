import assert from 'node:assert/strict';
import test from 'node:test';
import { moveLogs } from '../docs/transfer.mjs';

test('a transfer redistributes the same stock', () => {
  assert.deepEqual(moveLogs(0), { upstream: 80, downstream: 20 });
  assert.deepEqual(moveLogs(30), { upstream: 50, downstream: 50 });
  assert.deepEqual(moveLogs(80), { upstream: 0, downstream: 100 });
  for (let count = 0; count <= 80; count++) {
    const { upstream, downstream } = moveLogs(count);
    assert.equal(upstream + downstream, 100);
  }
});

test('rejects invalid quantities before they affect either store', () => {
  for (const count of [81, -1, 0.5, '30', null, NaN, Infinity]) {
    assert.throws(() => moveLogs(count), RangeError);
  }
});
