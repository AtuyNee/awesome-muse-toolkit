# Operate apps on the user's phone

## Agree the bounds before touching the device

- State the test flow before starting. Cover the objective, prerequisites, sequence, metrics, pass and fail criteria, safe bounds, and what data gets recorded, so the run produces evidence the next round can use.

- Check for an existing device connection before asking the user to pair again. Wireless debugging pairing often survives reboots while only the connect port changes, and another session may already hold the connection.

- Keep the run inside the approved scope. Menu navigation and measurement do not imply claiming rewards, pulling, buying, logging in, paying, deleting, or force stopping, and a supervised test does not become a recurring routine without the user's explicit approval.

- Stop input at the first side effect you did not intend, such as another app opening, a relogin loop, or a loading screen closing. Recover to a known screen when it is safe, disconnect cleanly, and report what happened before asking to touch the device again.

- Give a time estimate before a long build or test and let the user leave. They may watch something else and turn the connection off meanwhile, so agree what happens when they return instead of holding them watching the process, and pause cleanly when the link goes away. Build reconnects, backoff waits, and repeated measurements into the estimate instead of pricing only the clean run, and report at the upper bound without waiting to be asked.

- Return the phone to the app the user was reading, such as their chat in the browser, when testing ends. Leaving a test app in the foreground makes them hunt for the conversation you are reporting in.

## Navigate at the speed the screen allows

- Move fast through normal menus that are built to be tapped. Reserve strict verification for risky or hard to reverse actions, login and payment steps, and ad or junk popups.

- Verify the foreground app and a fresh frame before any coordinate tap. Never tap from a stale frame, a remembered layout, or a blind guess, and on an unknown screen read its structure, take one safe structured step, and learn from the result.

- Match the sensing method to the surface. Native screens expose a view hierarchy worth probing, while canvas and streamed cloud game screens do not, so judge those from the latest frame and known regions instead of waiting on a hierarchy dump. The exception is an app that itself relies on accessibility, where repeated dumps can churn the service being observed, so separate idle stability from dump triggered reconnects in the report.

- Batch a few known safe taps in one shell call when timing matters, and measure the alternatives on the real device before claiming one input channel is faster. Local spawn overhead says nothing about device-side cost.

- Re-verify the focused field after the keyboard opens before typing anything sensitive. The keyboard can shift the layout so a pairing token lands in a label field instead of its own, and if a secret appears in a screenshot or a plain field, clear it, revoke or rotate it, and delete the capture before continuing.

## Handle ads and redirects like a person

- Never tap Close, X, or any button drawn inside an ad. Ad controls are bait, and tapping one can open another app or a store page instead of closing anything.

- Press Back at once when an ad, safelink, or redirect takes over the screen or opens another app. Repeat Back until the original focus screen returns, and choose Cancel if an exit dialog appears.

- Wait out a rewarded ad that the user actually wants. Let the duration finish and the reward land, then press Back to return, instead of backing out early or tapping the ad's own close control.

- Verify the foreground app after recovering. Confirm the focus screen is really back before resuming taps, and count the interruption in the report rather than treating the run as clean.

## Measure and report only what was reached

- Name the exact stage every number belongs to, such as the cloud app menu, loading, title screen, or in-game menu. Scrolling inside a cloud gaming app is not game stream data, and frame rates during an ad are ad animation, not stream performance.

- Claim a stream only after the streamed content itself is on screen. Until then say the stream was not reached and name what blocked it, even when the surrounding pipeline numbers look good.

- Separate changed from verified. A frame difference proves the screen changed, and only a matched expected screen proves the step landed where intended, so label results accordingly instead of rounding up. Removing a known bottleneck is not a speed guarantee until the end to end path is measured on the device.

- Report with observation times and honest limits. Cover what was measured, what failed, what was never reached, and the state the device was left in, and let the user's own observation of their screen outrank your telemetry when they disagree.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Fix and verify offline first when a decoder, probe, or playbook change can be proven without the device, then spend the user's testing window only on data that needs real hardware.

- Let the user drive while you record when their reflexes read the screen faster than your loop, and compare your log against what they saw.
