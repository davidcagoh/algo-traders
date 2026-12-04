# Live Execution and Monitoring

Use this guide when building or operating a paper or live execution path from
this repository. It records reusable requirements from the Hyperliquid paper
run; project-specific gates and results remain in `records/`.

## Preconditions

- Pin the runtime by immutable image digest.
- Define the health check, alert path, and operator-owned recovery procedure.
- Keep execution credentials and deployment coordinates out of the repository.
- Declare which failures are allowed to affect the monitoring path versus order
  execution.

## Procedure

1. Build the actual deployment shape locally before calling it tested: container,
   bind mounts, non-root runtime, fresh checkout, and missing local caches.
2. Record the image digest and runtime configuration before the gate window.
3. Keep order execution independent from dashboard and database availability.
4. Give the browser only read-only access through explicit least-privilege
   policies and a publishable key.
5. Reconcile gate criteria from the live ledger using
   `packages/evaluation-framework/evaluation/live.py`.
6. Preserve dated audit records in `records/`; route new work to Beads.

## Deployment shape

Keep the strategy and deployment wrapper in the experiment repository while
using a pinned upstream runtime image. Add only the dependencies the strategy
needs in a thin extension image. Record the resulting image digest at the
start of a pre-registered run and do not rebuild during the gate window.

## Read-only observability

The paper run used a read-only SQLite connection, a periodic sync process,
Supabase tables protected by read-only browser policies, and a Vercel
dashboard. The monitoring path could fail without affecting order execution.
Service credentials remained on the VPS; the browser received only a
publishable key.

## Infrastructure references

Store non-committed deployment coordinates in a gitignored `.env.infra` file
as soon as a VPS is provisioned. Include the host, provider, healthcheck ID,
API username, and pointers to credentials without committing secrets.

## Source evidence

The concrete gate and dated records live in [`records/`](records/).

## Stop/Failure Conditions

- Do not treat an import-only check or dev-machine smoke run as deployment
  validation.
- Do not use a floating base-image tag for compiled dependencies.
- Do not continue a pre-registered run through an unrecorded runtime change.
- Do not let observability credentials grant write access to production data.

## Output

Pinned deployment configuration, health evidence, reconciliation verdict, and
dated operational records.
