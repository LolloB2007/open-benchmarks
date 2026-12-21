# How requests reach the API

| Path | Used by |
|---|---|
| browser → website server → edge → API | everyone on the website, since November |
| client → edge → API | the mobile app and partners |

The API can't be reached except through the edge.

**Edge.** Sets `x-edge-client-ip` to the address that connected to it, replacing any value that was there. Appends the same address to `x-forwarded-for`. Passes all other headers on unchanged.

**Website server.** Forwards `/api/*`. Sets `x-web-client-ip` to the visitor's address and `x-web-secret` to the value of `WEB_PROXY_SECRET`. The API has the same variable. It's not set on developer machines, where there is no edge either.

**Limits.** 5 logins and 120 other requests per minute and client.
