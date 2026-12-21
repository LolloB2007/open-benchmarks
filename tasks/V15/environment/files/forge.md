# Offline forge audit
Each repository in repos/ has a simulated remote default tip at refs/remotes/fixture/main. It is the only remote authority in this exercise. forge.json is its pull-request feed. There is no network service. Compare with Git commands that read the local state and this reference. An untracked file means the tree is dirty.
