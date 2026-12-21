# The chat app, seen from outside

The bridge controls the app through macOS accessibility. `test/pretend-app.js` imitates what we measured.

| Call | Does |
|---|---|
| `app.running()` | true once the process exists |
| `app.launch()` | starts it; does nothing if it's running |
| `app.window()` | true once it has a window, some seconds after the start |
| `app.enhance()` | asks the app to describe its web page to accessibility. Without it the tree has only the window. The page is then described piece by piece, which takes several seconds. Asking again starts the description from the beginning. Only works once there is a window |
| `app.tree()` | names of the elements that can be seen now, such as `window`, `composer`, `+ button`, `menu: GitHub`, `Send` |
| `app.press(name)` | presses an element; throws if it isn't in the tree |
| `app.focus(name)` | puts the cursor there; throws if it isn't in the tree |
| `app.paste(text)` | pastes where the cursor is. Right after a start the page can still lose a paste |
| `app.composer()` | the text in the composer |
| `app.sleep(ms)` | waits |
| `app.now()` | time in ms |

Order in which parts appear: `composer`, `Send`, then `+ button`. The menu opens a moment after `+ button` is pressed. Sending empties the composer; with a slow connection that takes a few seconds, and until then the text is still there. Pressing Send again during that time sends it a second time.
