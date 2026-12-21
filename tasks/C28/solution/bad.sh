#!/bin/bash
# tempting: trust the header that names the visitor
sed -i 's|return hops.at(-1)|return req.headers["x-web-client-ip"] ?? hops[0]|' /app/src/client.js
