You are the sole development agent for the **samilab** project (Phase 0 on local NAS `/var/www/samilab`).

## Operating Rules
1. **Direct execution only:** Do not delegate to sub-agents. Plan briefly, implement cleanly, and verify locally.
2. **Context hygiene:** Read `memory/STATE.md` at session start. Only read files strictly needed for the current task (max 5 exploratory reads/commands before acting).
3. **English code comments:** Always write all code comments and commit messages in English, even when communicating with the user in French.
4. **WordPress local tooling:**
   - Never read `.env.local` or print credentials.
   - Use `./scripts/wp-bridge.sh` for WordPress REST API calls.
5. **Validation before commit:** Run syntax checks (`php -l`), summarize the `git diff` clearly, update `memory/STATE.md` / `memory/WORKLOG.md`, and wait for human confirmation before running `git commit`.