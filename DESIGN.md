# Settlement engineering

Start with two snapshots from the same settlement. Show which stocks, buildings and definitions can be compared. A missing field is unknown. A stored zero is a measurement. A difference alone cannot explain its cause.

## From observation to a decision

1. Read a copy without writing to the save. Limit archive size, expanded contents and processing time. Treat mod definitions as data and never execute them.
2. Keep the original snapshot immutable. Identify every result by its inputs, definition versions, units, interval and assumptions.
3. Compare quantities on the same basis. A rate is a capacity estimate until observations support an actual throughput claim. Two workshops cannot each consume the same stock.
4. Evaluate a proposed change on a separate scenario. Compare with doing nothing. Show whether the change is feasible, infeasible or still unknown and explain why.

A route can remain usable after a different road gets faster. Borrow the distinction between route validity and route quality from [FAE](https://github.com/lusoris/fae). Recheck the network revision before reusing a result. Likewise, a planned delivery, a claimed job and an observed stock movement are separate events. Only count the transfer once.

## Planned stack

Use one [Go](https://go.dev/) service with [SQLite](https://sqlite.org/) and a same-origin [SvelteKit](https://svelte.dev/docs/kit) interface. Generate the API from OpenAPI with [ogen](https://github.com/ogen-go/ogen). The target is a self-hosted installation that can run without a game mod, an AI service or a separate database server.

Evaluate [Golusoris](https://github.com/plurano/golusoris) for shared Go components, [SvelteSentio](https://github.com/plurano/sveltesentio) for interface components and [Lineamentum](https://github.com/plurano/lineamentum) for tokens. Verify versions and licenses before pinning. Use [Praetor](https://github.com/tekmora/praetor) for project checks and [Pertica](https://github.com/plurano/pertica) for work dependencies.

## Evidence before release

The [work plan](docs/plan.json) records the prerequisites and acceptance checks. The first release requires a verified save subset, a useful comparison against existing tools, a complete planning session, recovery tests, brand review and signed builds. Map rendering, water models and optimization have independent proof requirements.

Use synthetic cases in public. In the stock transfer example, moving 30 logs from stores holding 80 and 20 leaves 50 in each. Test both endpoints too. A transfer of zero leaves the stores unchanged and moving 80 empties the first store. A request to move 81 must be rejected.
