sed -i 's/this.host.exit(0);/this.host.exec(BINARY, ["watch"]);/' /app/src/watcher.js
