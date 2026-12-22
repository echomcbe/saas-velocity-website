# One Job

Tiny everyday jobs, a few seconds each, getting faster. Three mistakes and you're fired, in writing.

Open `index.html` in a browser. There is nothing to install or build.

- **Clock in**: a normal run. **Today's shift**: the same jobs in the same order for everyone that day.
- **Pass the phone**: 2 to 6 people on one phone, last one employed wins.
- **Dare links** end in `#beat-14-sam`. They carry a first name and a score and nothing else. They work once the game is on a public web address.

| File | What it does |
| --- | --- |
| `js/jobs.js` | All the jobs. Add one to the `JOBS` list and it appears everywhere. |
| `js/draw.js` | Safety-sign drawing: people, hands, text |
| `js/main.js` | Screens, the run, promotions, the letter, saving |
| `js/audio.js` | Music and effects, made in code |
| `tools/check.js` | Proves every job can be won at every level and speed |
| `tools/people.js` | Plays with slow, shaky, human-like hands to find unfair jobs and see how long runs last |

A job needs an order (`say`), a colour, a time limit, what goes on the letter when it is lost (`sins`), and `init`, `step`, `draw` and `ai`.

Font: Overpass (SIL Open Font License, `fonts/OFL.txt`).
