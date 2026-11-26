# PyGDO Security

## Planned `/etc` change checks

The planned root-run periodic check requires `/etc` to be a local Git working
tree with an initial, reviewed baseline commit. On Mogwai, `/etc` is already
a Git repository, but it has no baseline commit yet. Keep the repository local
and restrict its `.git` directory to root.

Choose the baseline deliberately: configuration files may contain plaintext
credentials or private keys, and Git retains old contents in its history.
Keep such secrets out of the repository. Password hashes are also sensitive:
they can permit offline guessing, even if the site accepts that risk for this
experiment. Review paths before committing and avoid publishing raw diffs.

A future root-run check should compare tracked files against the baseline and
also report untracked paths; `git diff` alone does not show new files. It should
send a bounded change notification as a `$intruder` Codex event, without sending
file contents, credentials, or raw diffs. The operator can inspect a relevant
diff separately. Changes are observations, not proof of an intruder, and the
check does not identify the actor.

The module setting `security_etc_git_commit_hash` holds the full trusted
baseline commit ID (40-character SHA-1 or 64-character SHA-256). An empty
value means no baseline is configured. It is not automatically updated when
files change; a future checker must verify the ID resolves to a commit in the
intended `/etc` repository and report a missing or invalid baseline as a
monitoring failure, not as a clean result. A Git commit can race with file
updates and is not an atomic filesystem snapshot.

Periodic Git checks cannot detect a change that is reverted between runs, and
Git does not record file ownership or all permission changes. Symlinks and
ignored or unreadable files also need explicit handling. A cronjob is suitable
for periodic checks; this plan does not require a continuous inotify watcher.

This is a plan, not a deployed monitor: no cronjob or root worker is installed
by this document.
