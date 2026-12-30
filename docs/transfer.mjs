export function moveLogs(count) {
  if (!Number.isInteger(count) || count < 0 || count > 80) {
    throw new RangeError('Choose a whole number of logs from 0 to 80.');
  }
  return { upstream: 80 - count, downstream: 20 + count };
}
