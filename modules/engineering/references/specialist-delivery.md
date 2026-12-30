# Specialist delivery

For bug fixes, measured optimization and visual parity repairs, resolve the endpoint before production edits. Analysis, disposable experiments and audits stop at their requested output.

1. Read package-root `shared/working-defaults.md`. Preserve explicit instructions and the calling workflow's contract. With neither, apply the project endpoint or default to `verified-locally`. Work in the current checkout and leave changes uncommitted and unpushed for this default. Report observed checks and gaps.
2. Keep delivery separate from permission. Honor existing grants and `commit-push: ask` for unapproved writes. A project preference alone cannot authorize automatic merging. Only explicit automatic merge intent or explicit invocation of fudge:ship-auto does. Continue authorized work if a later step lacks permission.
3. Use `references/modules/shipping/references/pr-delivery.md` for the selected Git workflow, verification isolation and any requested publishing. Establish PR isolation before editing. Follow `references/modules/engineering/guide.md` for discovery and `references/modules/verification/guide.md` for acceptance and regression checks. Do not re-enter the shipping router. Return evidence to a shipping caller so it can finish delivery once, or complete the authorized standalone endpoint.
