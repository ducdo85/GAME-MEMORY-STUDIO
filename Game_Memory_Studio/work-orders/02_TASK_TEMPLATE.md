# 11 — Phiếu giao việc / review template
## A. Task
- Group ID / Assignment ID / Work order / Module:
- Lease ID / assigned by / reviewer / status:
- Trusted registry version / contract hash / base commit:
- Worktree / branch / allowedRoots / allowedFiles:
- Guard output (changed list includes dirty/staged/untracked, both rename paths):
- Owner AI / Reviewer:
- Base commit / Contract version:
- Required documents read:
- Feature IDs:
- Files allowed to edit:
- Out of scope:
- Dependencies and mocks:
- Input/output/state:
- Validation/security/privacy:
- Expected artifacts:
- Test IDs, perf target:
- Questions/RFC needed before start:
- Definition of done:
## B. Implementation plan (AI điền trước khi code)
1. Bản chất tính năng giải quyết:
2. Luồng chính:
3. Error branches (invalid/unauthorized/partial/stale/exit/cancel/timeout):
4. Threading, resource ownership/dispose:
5. Storage/compatibility:
6. UI & logging:
7. Test cases:
8. Library & exact pinned version + license + source:
9. Dependencies awaiting integration:
## C. Handoff report (AI điền sau khi code)
- Task and git commit/branch:
- Summary and feature IDs DONE / PARTIAL / NOT DONE:
- Changed files, why:
- Public API/contract change? If yes approved RFC:
- How to run and reproduce on fixture:
- Tests (ID, command, PASS/FAIL/NOT RUN/BLOCKED, OS, commit, output):
- Benchmark (dataset/hardware/build, p50/p95, memory/error):
- Dependencies/license notices:
- Security/privacy checks:
- Known defects / remaining limitations:
- Integration steps for next AI:
- Rollback steps:
- Requested reviewer decisions:
## D. Independent review
- [ ] Contract match, IDs correct, no breaking change
- [ ] Ownership respected, architecture dependency direction
- [ ] Policy scope checked before native/file actions
- [ ] Error/missing handling, cancellation, dispose, thread safety
- [ ] Correctness fixture and boundary tests
- [ ] No hidden actions or unauthorized data, no memory write
- [ ] Performance measured honestly
- [ ] UI state/labels/limits accurate
- [ ] Reproducible exact dependencies & license
- [ ] Documentation / follow-up issues
Decision: APPROVE / REQUEST CHANGES / BLOCKED
Reviewer findings (severity, location, reproduction, expected, actual, suggested fix):
## E. RFC / ADR
RFC-ID, author, proposed interface/decision, rationale, alternatives, costs, affected modules, compatibility/migration, tests, security implications, requested review, deadline. ADR records Accepted/Rejected/Superseded, date, approvers, resulting contract version.
