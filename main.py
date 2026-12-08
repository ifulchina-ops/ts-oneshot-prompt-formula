"""One-Shot TypeScript Prompt Formula entry.

Writes the reusable prompt formula to /output/entry.txt for the judge.
"""

import os

ENTRY = (
    "ONE-SHOT TYPESCRIPT FORMULA. Paste: Build {{APP}} on {{STACK}}. "
    "Non-negotiables: tsconfig strict:true + noUncheckedIndexedAccess "
    "+ exactOptionalPropertyTypes; no any, @ts-ignore, or non-null "
    "assertions; model state as discriminated unions; validate every "
    "boundary (API, env, storage) with zod; return Result<T,E>, "
    "never throw across modules, log once at the edge with context; "
    "pure domain core, effects only in infra. Layout: src/domain, "
    "src/app, src/infra, tests mirror src. Domain tests first "
    "(vitest); domain coverage >=80%. Gates, all green or not "
    "shipped: tsc --noEmit, eslint --max-warnings=0, prettier "
    "--check, vitest run, build. Loop: smallest slice -> run gates "
    "-> fix root cause, never weaken a rule to pass -> paste gate "
    "output as proof; re-run all gates after the last fix. Ship "
    "report: gates green, test count, files changed, known risks. "
    "Blocked? State blocker + options; never fake done. Variants: "
    "API adds contract tests; UI adds Playwright smoke + axe a11y "
    "check."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
