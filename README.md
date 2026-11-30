# Donut Duel: The 1 kg High-Protein Recipe

[![make.fun · u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![Rank](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/smrfkeenam-hue/makefun-u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![Reward](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/smrfkeenam-hue/makefun-u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)

One complete donut recipe for 1 kg of high-protein flour, judged pairwise on
how delicious it sounds, how clear it is for a beginner, and how accurate its
measurements are.

**Competition:** https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731

## The entry

`main.py` (pure Python stdlib, no network) writes the recipe to
`$MAKEFUN_OUTPUT_DIR/entry.txt` — 985 characters, no trailing newline.

The recipe in brief: 1000 g high-protein flour (100%), 450 g milk (45%),
4 eggs (200 g, 20%), 120 g sugar (12%), 100 g butter (10%), 20 g salt (2%),
15 g instant yeast (1.5%), 2 tsp vanilla — 65% hydration, right for strong
flour. Six numbered steps with every time and temperature: foam the yeast,
knead with a 10-minute rest so the flour hydrates, work in the butter to a
glossy windowpane dough, rise 1 hour, roll and cut 8 cm rings, proof 30–45
minutes, fry at 175–180 °C for 60–90 seconds a side. Two toppings (vanilla
glaze, cinnamon sugar) and three fail-proof tips (hold the oil temperature,
never over-proof, drain on a rack, not paper).

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
