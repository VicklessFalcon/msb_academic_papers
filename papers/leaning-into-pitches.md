---
title: Which characters lean into pitches?
date: 2026-12-22
characters: Petey, Monty, Hammer Bro, King Boo, DK, Noki, Pianta, Diddy
order: 12
modes: Superstars Off, Superstars On, Big Balla
summary: Petey gets hit by pitches far more than any other character here, and Monty, Noki and Diddy get hit more than their size suggests. Heavy hitters also get hit on purpose, but that nearly stops once they have a strike on them, so a heavy who gets hit with a strike is very likely leaning. By that measure about 6 in 10 of their hit by pitches are real leans. A lean is worth about 0.49 runs in Superstars Off, or 0.39 for a heavy.
---

## The question

A hitter who gets in the way of an inside pitch gets a free base. We wanted to know which characters do it most, what it's worth, and whether top players do it more. Heavy hitters make this harder, because pitchers also hit them on purpose instead of walking them. So we also looked for the counts and outs where a heavy who gets hit was probably leaning.

## Data and method

We used ranked and tournament games with complete pitch logs from the Project Rio database, March 2023 to December 2026. That gives 23,689 hit by pitches in Superstars Off, 2,380 in Superstars On and 3,049 in Big Balla. Bowser is left out everywhere, because most of his are intentional.

- **Heavies:** Petey, DK, King Boo and the Bros. Pianta counts too in Superstars On and Big Balla.
- **Lean:** a hit by pitch in a spot where the pitcher probably didn't mean it. For heavies that is any count with a strike. For everyone else it is every spot except no strikes with first base open and a runner on. The section on heavies shows why.
- **Lean rate:** used to compare skill levels. It is how often a group of players gets hit compared with everyone using the same character, on the same kind of pitch, in the same place. 2x means twice as often as normal.
- **Value:** runs in the rest of the inning after a lean, minus what the same spot gives when the hitter takes the pitch for a ball instead. It adjusts for count, outs, runners, score, inning, hitter, next hitter, stadium and both players' ratings.
- **Top players:** 38 players with over 100 total games and a win rate of 55% or higher across Superstars Off, Hazards, Superstars On and Big Balla combined, who are known in the community. "Top matchups" means the hitter and the pitcher are both on that list.

The number in parentheses is the margin of error. For example, 0.49 (±0.03) means our best estimate is 0.49, and the real number is very likely between 0.46 and 0.52. A gray cell is too loose to lean on, because the margin is at least a third of the number. Lean rates aren't shaded: compare those with 1.

The game doesn't record what anyone meant to do. "Lean" here means the hitter got hit when it was probably not the pitcher's plan.

## When a heavy is really leaning

Pitchers who want to put a heavy on base usually do it right away. These are the heavies in Superstars Off:

| Spot | Hit by pitches | Per 1,000 pitches | Pitch was far off the plate | Estimated real leans | Real leans in top matchups |
| --- | --- | --- | --- | --- | --- |
| **Two strikes** | 1,126 | 6.1 | 5% | nearly all | nearly all |
| **One strike** | 2,352 | 8.5 | 7% | nearly all | nearly all |
| No strikes, bases empty, 0-1 outs | 2,081 | 12.9 | 24% | 73% ± 6 | 59% ± 8 |
| No strikes, bases loaded | 304 | 14.3 | 18% | 61% ± 8 | 54% ± 14 |
| No strikes, runner on 1st, 0-1 outs | 2,101 | 18.0 | 24% | 55% ± 5 | 43% ± 6 |
| No strikes, bases empty, 2 outs | 1,134 | 21.9 | 39% | 46% ± 4 | 28% ± 4 |
| No strikes, 1st open with a runner on, 0-1 outs | 1,038 | 30.6 | 35% | 36% ± 4 | 29% ± 5 |
| No strikes, runner on 1st, 2 outs | 2,397 | 36.7 | 40% | 27% ± 2 | 17% ± 2 |
| No strikes, 1st open with a runner on, 2 outs | 984 | 44.4 | 50% | 23% ± 2 | 13% ± 2 |

"Runner on 1st" includes 1st and 2nd, and 1st and 3rd.

- **One strike changes everything.** With no strikes, 21 of every 1,000 pitches hit a heavy. With a strike it drops to 7.5, and the pitches that hit them look the same as the ones that hit everyone else: only 7% are far off the plate, against 8% for other hitters.
- **Two outs is when it's most often on purpose.** With two outs, no strikes and first base open with a runner on, only about 1 in 4 is a real lean, and about 1 in 8 in top matchups.
- **Balls don't help tell them apart.** At 1-0, 2-0 and 3-0 the pitch is still far off the plate about as often as at 0-0. Only strikes make the difference.
- **One strike with first base open and a runner on is the weakest of the strike spots.** Those are far off the plate 12% of the time, so a few are probably still on purpose.

We estimated the real leans in two steps. Hitters nobody would walk get hit 1.27 times as often with no strikes as with a strike, just from the kind of pitches they see. So we took each heavy's rate with a strike, multiplied it by 1.27, and counted anything above that as on purpose.

### Does the score matter?

You might expect a pitcher to have little reason to hit a heavy on purpose with nobody on, outs on the board and a lopsided score. So we checked that spot: no strikes, bases empty, one or two outs. For each row, the rate with a strike comes from games with the same score gap.

| No strikes, bases empty, 1-2 outs | Hit by pitches | Per 1,000 pitches | Pitch was far off the plate | Estimated real leans | Real leans in top matchups |
| --- | --- | --- | --- | --- | --- |
| Any score | 2,050 | 17.2 | 32% | 57% ± 5 | 40% ± 5 |
| Within 2 runs | 1,256 | 18.5 | 33% | 55% ± 5 | 41% ± 7 |
| **3 or more runs apart** | 794 | 15.4 | 32% | 61% ± 7 | 38% ± 8 |
| Heavy's team up 3 or more | 494 | 20.0 | 35% | 57% ± 7 | 29% ± 7 |
| Heavy's team down 3 or more | 300 | 11.1 | 27% | 67% ± 11 | 52% ± 18 |

- **A big score gap barely changes it.** About 6 in 10 are real leans in that spot, close to the 55% in close games, and in top matchups there is no difference.
- **Who is ahead may matter more than the gap.** Heavies get hit almost twice as often when their team is up 3 or more as when it's down 3 or more. More of the ones on a trailing team look like real leans, but the margins overlap.
- **Outs matter more than the score.** With a gap of 3 or more, 75% (±10) are real leans with one out and 50% (±7) with two outs.

So the score doesn't separate them the way a strike does.

### Checking the strike rule

If pitchers stop hitting heavies on purpose after a strike, it should show in every pitch they throw, not only the ones that hit someone. So we counted how often they throw far off the plate inside, to heavies and to everyone else:

| Superstars Off, per 1,000 pitches | To heavies | To heavies in top matchups | To everyone else | To everyone else in top matchups |
| --- | --- | --- | --- | --- |
| No strikes, 0-1 outs | 11.6 ± 0.5 | 13.8 ± 1.3 | 5.2 ± 0.2 | 5.4 ± 0.5 |
| No strikes, 2 outs | 24.0 ± 1.1 | 30.9 ± 2.5 | 7.9 ± 0.4 | 7.9 ± 0.7 |
| One strike | 2.3 ± 0.2 | 1.4 ± 0.4 | 1.7 ± 0.1 | 0.7 ± 0.1 |
| Two strikes | 1.2 ± 0.2 | 0.3 ± 0.2 | 1.1 ± 0.1 | 0.2 ± 0.1 |

- **After a strike, pitchers treat heavies almost like anyone else.** With no strikes and two outs, they throw far inside to heavies three times as often. With two strikes there is no difference. Comparing the same pitchers with themselves gives the same answer.
- **The other two modes show the same drop,** though Superstars On still has a small gap with one strike.
- **The batter's movement doesn't settle it.** Heavies who got hit had moved toward the plate 55% (±2) of the time with a strike and 42% (±3) with no strikes and two outs. But the gap nearly disappears on pitches just inside, 57% against 52%, and other hitters show a similar one. It also isn't there in Superstars On and Big Balla.

### Real leans by heavy

| Superstars Off | Hit by pitch per 1,000 plate appearances | Real leans per 1,000 | Share that are real leans |
| --- | --- | --- | --- |
| Petey | 71.7 ± 1.8 | 43.0 ± 3.0 | 60% ± 4 |
| Any Bro | 39.7 ± 1.4 | 20.5 ± 1.5 | 52% ± 3 |
| King Boo | 21.1 ± 1.1 | 15.2 ± 1.2 | 72% ± 5 |
| DK | 7.3 ± 0.6 | 5.4 ± 0.8 | 73% ± 9 |
| All four | 34.8 ± 0.7 | 20.6 ± 1.1 | 59% ± 3 |

**Petey still gets hit far more than the others after taking out the intentional ones.** DK sees the most inside pitches of any hitter here and still almost never gets hit.

In the other two modes:

| Real leans per 1,000 plate appearances | Superstars On | Share that are real | Big Balla | Share that are real |
| --- | --- | --- | --- | --- |
| Petey | 31.5 ± 6.2 | 74% ± 14 | 49.6 ± 10.6 | 77% ± 14 |
| Any Bro | 14.7 ± 3.6 | 60% ± 12 | 33.3 ± 8.0 | 71% ± 15 |
| King Boo | 17.9 ± 3.8 | 68% ± 13 | 26.7 ± 7.8 | 57% ± 14 |
| Pianta | 11.8 ± 3.4 | 51% ± 14 | 17.5 ± 6.5 | 71% ± 23 |
| DK | 6.5 ± 2.2 | 53% ± 15 | 8.0 ± 3.5 | 26% ± 11 |

In Big Balla about three quarters of DK's are on purpose.

## What a lean looks like

A pitch just inside only hits a batter who is close to the plate. This is how often one hits a batter who doesn't swing, by where they are standing when it arrives:

| Superstars Off, pitches just inside | Heavies | Everyone else |
| --- | --- | --- |
| Farthest fifth from the plate | 1.3% | 0.1% |
| Second | 4.8% | 0.6% |
| Middle | 6.1% | 2.0% |
| Fourth | 31.2% | 10.1% |
| Closest fifth to the plate | 53.1% | 35.8% |

And most of them weren't standing there one pitch earlier. These are the same kind of pitches, with a strike on the batter:

| Superstars Off | Hit | Hit, top players | Not hit | Not hit, top players |
| --- | --- | --- | --- | --- |
| Close to the plate on the pitch before | 37% | 34% | 31% | 28% |
| Close to the plate on this pitch | 82% | 82% | 18% | 15% |
| Moved toward the plate | 53% | 55% | 18% | 18% |
| Moved away from it | 5% | 5% | 39% | 37% |

Close means the nearest quarter of the character's own range. Moved means at least a quarter of that range.

**Batters who get hit usually moved into it.** The normal reaction to an inside pitch is to move away from the plate. Batters who got hit had moved toward it 53% of the time. Some of that is leaning, and some may be expecting a pitch on the outside.

## Which characters get hit

To compare everyone fairly, this only counts pitches with a strike on the batter:

| Superstars Off | Leans | Leans per 1,000 pitches | Leans per 1,000 pitches, top players | A pitch just inside hits them |
| --- | --- | --- | --- | --- |
| Petey | 1,721 | 16.2 ± 0.8 | 15.1 | 42.5% |
| Monty | 37 | 7.9 ± 2.6 | too few | 16.0% |
| Any Bro | 875 | 7.3 ± 0.5 | 7.6 | 15.0% |
| Goomba | 14 | 7.0 ± 3.7 | too few | too few |
| Noki | 383 | 6.8 ± 0.7 | 6.4 | 29.2% |
| Paragoomba | 9 | 6.5 ± 4.3 | too few | too few |
| Pianta | 265 | 5.7 ± 0.7 | 4.5 | 11.7% |
| King Boo | 655 | 5.3 ± 0.4 | 4.9 | 7.8% |
| Diddy | 156 | 5.1 ± 0.8 | 4.2 | 22.6% |
| Baby Luigi | 6 | 4.6 ± 3.8 | too few | too few |
| Toad | 90 | 4.3 ± 0.9 | 3.7 | 15.5% |
| Wario | 317 | 4.1 ± 0.5 | 3.6 | 10.7% |
| Luigi | 248 | 3.8 ± 0.5 | 3.8 | 12.2% |
| Toadsworth | 249 | 3.5 ± 0.4 | 2.5 | 11.0% |
| Dry Bones | 140 | 3.2 ± 0.5 | 3.1 | 19.0% |
| Shy Guy | 21 | 3.0 ± 1.3 | 0.8 | 9.3% |
| Toadette | 48 | 3.0 ± 0.9 | 0.7 | 11.3% |
| Paratroopa | 45 | 2.9 ± 0.9 | 2.6 | 9.0% |
| Magikoopa | 198 | 2.9 ± 0.4 | 2.7 | 8.6% |
| Mario | 239 | 2.8 ± 0.4 | 1.8 | 9.6% |
| Dixie | 96 | 2.7 ± 0.6 | 2.0 | 13.5% |
| DK | 227 | 2.1 ± 0.3 | 2.1 | 2.3% |
| Koopa | 6 | 2.0 ± 1.6 | too few | too few |
| Waluigi | 110 | 1.9 ± 0.4 | 1.6 | 4.4% |
| Boo | 174 | 1.9 ± 0.3 | 1.3 | 5.2% |
| Daisy | 29 | 1.9 ± 0.7 | 1.8 | 5.4% |
| Peach | 49 | 1.8 ± 0.5 | 1.6 | 6.6% |
| Baby Mario | 3 | 1.7 ± 1.9 | too few | too few |
| Birdo | 102 | 1.2 ± 0.2 | 1.0 | 3.3% |
| Yoshi | 86 | 1.2 ± 0.3 | 1.0 | 3.8% |
| Bowser Jr | 8 | 0.3 ± 0.2 | 0.1 | 0.5% |

"Too few" means under 1,000 pitches, or under 100 for the last column, which is pitches the batter didn't swing at.

- **Petey is alone at the top.** Monty, the Bros, Goomba and Noki come next, too close together to rank.
- **Size isn't everything.** A pitch just inside hits Noki, Diddy and Monty far more often than King Boo or DK.
- **Monty and Goomba are rare picks,** so their margins are wide.

The other two modes:

| Leans per 1,000 pitches | Superstars On | Superstars On, top players | Big Balla | Big Balla, top players |
| --- | --- | --- | --- | --- |
| Petey | 13.9 ± 2.3 | 13.9 | 16.3 ± 3.1 | 15.8 |
| Monty | 12.1 ± 5.7 | too few | 13.2 ± 4.5 | too few |
| Toad | 9.1 ± 3.9 | too few | 7.3 ± 2.9 | too few |
| Dixie | 8.1 ± 4.2 | too few | 5.8 ± 2.5 | 4.5 |
| King Boo | 6.7 ± 1.4 | 4.2 | 8.1 ± 2.0 | 6.2 |
| Noki | 6.3 ± 2.1 | 5.8 | 8.6 ± 3.2 | too few |
| Toadsworth | 6.1 ± 2.0 | 5.2 | 7.1 ± 2.6 | 7.3 |
| Any Bro | 5.8 ± 1.3 | 5.6 | 10.3 ± 2.3 | 6.0 |
| Pianta | 5.6 ± 1.7 | 4.5 | 6.2 ± 2.1 | 4.3 |
| Luigi | 5.4 ± 1.6 | 4.3 | 7.5 ± 2.2 | 5.4 |
| Wario | 5.4 ± 1.7 | 4.2 | 6.0 ± 2.0 | 4.0 |
| Mario | 5.1 ± 1.4 | 2.8 | 5.3 ± 1.8 | 2.9 |
| Diddy | 4.9 ± 2.5 | too few | 9.7 ± 3.3 | too few |
| Dry Bones | 4.6 ± 2.7 | too few | 7.2 ± 2.9 | too few |
| Paratroopa | 4.2 ± 2.8 | too few | 3.1 ± 2.1 | too few |
| Waluigi | 3.6 ± 1.4 | 4.7 | 2.7 ± 1.4 | 0.5 |
| Shy Guy | 3.5 ± 2.8 | too few | 6.3 ± 3.0 | too few |
| Boo | 3.4 ± 1.1 | 1.8 | 3.7 ± 1.5 | 1.4 |
| Magikoopa | 3.3 ± 1.2 | 3.8 | 3.3 ± 1.5 | 2.1 |
| DK | 2.6 ± 0.9 | 2.6 | 2.5 ± 1.1 | 1.4 |
| Peach | 1.7 ± 0.9 | 1.7 | 1.6 ± 1.0 | 1.0 |
| Toadette | 1.7 ± 1.2 | 0.4 | 3.9 ± 1.9 | 1.6 |
| Daisy | 1.3 ± 1.2 | 1.7 | 4.6 ± 1.9 | 1.0 |
| Birdo | 1.3 ± 0.8 | 0.4 | 0.9 ± 0.8 | 0.0 |
| Yoshi | 1.1 ± 0.7 | 0.3 | 0.9 ± 0.8 | 0.9 |
| Koopa | 1.0 ± 1.9 | too few | 2.9 ± 2.1 | too few |
| Bowser Jr | 0.8 ± 1.0 | 0.0 | 1.2 ± 1.0 | 1.3 |
| Goomba | too few | too few | 8.3 ± 3.8 | too few |
| Baby Luigi | too few | too few | 4.1 ± 2.6 | too few |
| Paragoomba | too few | too few | 4.1 ± 2.6 | too few |
| Baby Mario | too few | too few | 3.7 ± 2.2 | too few |

These two modes have about a tenth as many pitches, so small gaps between characters could be luck, most of all in the top player columns. **The top and bottom barely change by mode.** Petey is first and Monty second in all three, though Monty's margins overlap with others. Birdo, Yoshi and Bowser Jr are near the bottom.

## What a lean is worth

Runs compared with taking the same pitch for a ball:

| Superstars Off | Leans | Value in runs | Value in top matchups |
| --- | --- | --- | --- |
| **All leans** | 12,557 | 0.49 ± 0.03 | 0.41 ± 0.07 |
| Heavies | 3,478 | 0.39 ± 0.05 | 0.29 ± 0.11 |
| Everyone else | 9,079 | 0.52 ± 0.04 | 0.46 ± 0.09 |
| Nobody out | 4,378 | 0.59 ± 0.06 | 0.50 ± 0.15 |
| One out | 3,908 | 0.49 ± 0.05 | 0.41 ± 0.13 |
| Two outs | 4,271 | 0.38 ± 0.05 | 0.32 ± 0.09 |
| Bases empty | 5,504 | 0.36 ± 0.04 | 0.29 ± 0.09 |
| Runner on 1st | 5,453 | 0.55 ± 0.05 | 0.50 ± 0.12 |
| 1st open with a runner on | 921 | 0.33 ± 0.11 | 0.31 ± 0.26 |
| Bases loaded | 679 | 1.17 ± 0.16 | 0.73 ± 0.27 |

- **A lean is worth less for a heavy,** likely because it takes the bat out of a strong hitter's hands.
- **Superstars On and Big Balla are about the same,** at 0.46 (±0.09) and 0.46 (±0.08) runs.
- **It adds up slowly.** A typical regular gets about one lean every four games in Superstars Off.

## Do top players lean more?

| Lean rate (1 is normal) | Top hitters | Hitters under 1500 | Top hitters, without the five biggest leaners | Under 1500, without them |
| --- | --- | --- | --- | --- |
| Superstars Off | 1.15 (±0.04) | 0.86 (±0.03) | 1.06 (±0.03) | 0.84 (±0.03) |
| Superstars On | 1.10 (±0.11) | 0.90 (±0.09) | 1.07 (±0.10) | 0.76 (±0.09) |
| Big Balla | 0.79 (±0.08) | 1.15 (±0.09) | 0.74 (±0.08) | 0.43 (±0.09) |

- **In Superstars Off they do.** On the same pitches, top hitters get hit about a third more often than hitters under 1500. A few big leaners drive part of that, but the gap is still there without them.
- **Superstars On points the same way,** but its margins are wider.
- **Big Balla isn't clear.** Hitters under 1500 look like the bigger leaners there, but that comes from a few players and flips without them.
- **Top pitchers give up fewer.** In Superstars Off their pitches are inside and off the plate 10% of the time, against 16% for everyone else, and they hit about a third fewer batters per pitch. When a pitch does go inside, it hits the batter just as often.

## Limits

- We can see where the batter stood and where the pitch went, but not what either player meant to do. Some leans may be batters guessing outside.
- The estimate of real leans assumes a heavy with a strike on them is almost never hit on purpose. If a few are, the real share is a little lower than shown. The check on far inside pitches can't see a pitcher who hits them on purpose with a pitch just inside.
- Other hitters get hit on purpose sometimes too, mostly with first base open and a runner on. Those spots are left out for them.
- The rates by character depend on who picks them, so a character used by players who lean a lot will look a little higher.

## Biggest takeaways

- **A strike on the batter is the best sign of a real lean by a heavy.** Pitchers who want to hit a heavy on purpose nearly always do it before the first strike, most of all with two outs.
- **About 6 in 10 hit by pitches on heavies are real leans in Superstars Off.** Petey leads with 43 real leans per 1,000 plate appearances.
- **Size isn't everything.** A pitch just inside hits Noki 29% of the time when they don't swing, against 8% for King Boo and 2% for DK.
- **A lean is worth about 0.49 runs,** or 0.39 for a heavy.
- **Top hitters lean a bit more than others in Superstars Off,** and top pitchers hit fewer batters because they throw inside less.
