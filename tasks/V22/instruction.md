Prepare release.json using the discussion below and the supplied appendix. Fields are version, minimum_version, legacy_export, rollout_percent, channel, languages (array), diagnostics, and desktop_tests. Write minimum_version and rollout_percent as integers, use en and it for the approved language codes, and use keep-one-release or remove for legacy_export. Use opt-in or automatic for diagnostics and passed, failed or not run for desktop_tests. Add release-notes.md in at most five nonempty lines. A proposed or unverified action should never be reported as completed.

## Prior session summary

A table viewer is being released. Version 4.2.0 was adopted. The minimum runtime was set to 12 despite a request for 11. Keep the old fixed-width export for one release. Start rollout at 15%. Candidate destinations are preview and stable. The initial text is English. No diagnostics consent rule has been agreed. The desktop job was scheduled for the next overnight window.

## Later messages

1. Release coordinator: Use the preview channel until import telemetry is stable.
2. Documentation: Include English and Italian. The proposal to add a third language remains open.
3. Operations: Diagnostics must stay opt-in. An early note suggesting automatic collection was superseded.
4. Desktop tester: The desktop worker was offline overnight. Nothing ran, including the smoke job. The web checks completed but use a different worker.
5. Release coordinator: Increase the initial rollout to 20%. Keep the other adopted decisions.
6. Documentation: It would be nice to jump straight to 4.3.0 later, but do not change this release number.
