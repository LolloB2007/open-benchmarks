# price-bot

`PriceFeed` asks the broker for the price of each symbol every 5 seconds and passes it to the strategies.

- `scheduler.every(ms, task)` in `src/scheduler.js` behaves like the one in our Java version: **a task that throws, or whose promise rejects, isn't run again.** Other code relies on that, so leave it as it is.
- The broker client throws `BrokerError` for answers it understands, and anything else for the rest.
- `feed.status()` is shown in the window.
- Strategies are called in the order they were added.
