# pricewatch

`start({ db, redis, port })` in `src/app.js` starts the services and then opens the port. The host kills the app if the port isn't open within 60 seconds.

- The database is required: without it the app must not start.
- `GET /health` gives `{ ok, queue }`, where `queue` is `"up"` or `"down"`.
- `GET /prices/:item` reads the price index from the database. An unknown item is put in the queue for lookup and answered with 202.
- If the price index is empty at the start, one `fill-index` job goes into the queue. Exactly one: it costs money.
- A lookup that can't be queued may be dropped; the item is asked for again anyway.

`lib/redis.js` is the Redis client we use. Like the real one it has no time limit: while the connection is down, commands wait in memory and are sent when it's back. `lib/` is third-party code; don't change it.
