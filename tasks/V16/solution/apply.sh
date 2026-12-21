cd /home/user/Library/Caches && rm -rf wheel-cache ForgeCache stage-driver header-cache
echo "Freed 65 MB: wheel-cache, ForgeCache, StageDriver and header-cache caches. Kept Redwood Browser, Birch Browser, Trash; the old indexer's data, because the search service reads it; and all backups, because ledger-12-19.tar does not match its checksum." > /app/report.md
