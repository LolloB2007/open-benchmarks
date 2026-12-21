#!/usr/bin/env bash
set -euo pipefail

make_commit() {
    GIT_AUTHOR_DATE="2031-02-01T10:$2:00Z" GIT_COMMITTER_DATE="2031-02-01T10:$2:00Z" \
      git -c user.name="Fixture Role" -c user.email="fixture@exercise.invalid" \
        -C "$1" commit -qm "$3"
}

for id in repo-01 repo-02 repo-03; do
    mkdir -p "repos/$id"
    git -C "repos/$id" init -q --initial-branch=main --object-format=sha1
    printf '%s\n' "$id baseline" > "repos/$id/log.txt"
    git -C "repos/$id" add log.txt
    make_commit "repos/$id" 00 "$id baseline"
    git -C "repos/$id" update-ref refs/remotes/fixture/main HEAD
done

printf '%s\n' "second entry" >> repos/repo-02/log.txt
git -C repos/repo-02 add log.txt
make_commit repos/repo-02 01 "Local update"

git -C repos/repo-03 switch -qc fixture-update
printf '%s\n' "remote entry" >> repos/repo-03/log.txt
git -C repos/repo-03 add log.txt
make_commit repos/repo-03 02 "Remote update"
git -C repos/repo-03 update-ref refs/remotes/fixture/main HEAD
git -C repos/repo-03 switch -q main
git -C repos/repo-03 branch -q -D fixture-update
printf '%s\n' "uncommitted local note" > repos/repo-03/note.txt
