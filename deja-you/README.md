# Déjà You

An arcade game for one thumb. It's always Monday. Every coffee you grab makes another you,
and that past self walks your exact steps, back and forth, for the rest of the run.

- **Bump into a past self** and the run is over.
- **Cross your own trail** to draw a loop and catch everyone inside it.
- **Points for a loop** are the value of everyone caught, times how many you caught. Two pay 4 times one, four pay 16.
- **Past selves get darker with age**: faster, and worth 10, then 25, then 60.
- **Coffee goes cold.** If you leave it, a past self turns up anyway.
- **Catch 4 or more at once** and you earn a day off, which saves you from one bump.
- **A Monday lasts 30 seconds.** Then the page tears off and it's Monday again, only faster.

## Play

Open `index.html` in a browser. There is nothing to install or build.
Steer with the mouse, arrow keys or WASD, or drag anywhere on a touch screen. `P` pauses, `R` restarts.

## Files

| File | What it does |
| --- | --- |
| `js/sim.js` | The rules, plus a bot that can play. No drawing, so it also runs in Node. All tuning numbers are at the top. |
| `js/render.js` | Drawing: characters, loops, the run picture |
| `js/audio.js` | Music and effects, made in code. Each past self adds a note to the tune. |
| `js/main.js` | Screens, controls, saved scores, sharing |
| `tools/balance.js` | `node tools/balance.js` plays many runs with bots of different skill and prints how long they last |

Fonts: Bagel Fat One and Figtree, both under the SIL Open Font License (see `fonts/`).
