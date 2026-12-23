---
title: Walk or pitch to Bowser?
date: 2026-12-21
characters: Bowser
order: 1
modes: Superstars Off, Superstars On, Big Balla
summary: When Bowser is pitched to in Superstars Off, he makes an out 57% of the time and hits a home run 19% of the time. The stadium matters: he makes an out 62% of the time at Peach Garden and 51% at Bowser Castle. A walk gives up that chance at an out. Even so, he is walked in about 30% of his plate appearances, and the average walk gives his team about 0.10 extra runs and 1.4 points of win chance. The exception is two outs, where walks save a little. Weak contact and chemistry matter too: he makes an out on 60% of barely nice balls, and a runner with good chemistry brings his outs down to about even. In Superstars Off, each walk to Petey costs even more.
---

## The question

Bowser is the best hitter in the game, so pitchers often put him on base rather than face him, usually by hitting him with the first pitch. We wanted to know what really happens when you pitch to him, and whether walking him saves runs.

## Data and method

We used ranked and tournament games with complete pitch logs from the Project Rio database, March 2023 to December 2026. That gives 99,062 Bowser plate appearances in Superstars Off, 10,669 in Superstars On and 7,099 in Big Balla.

- **Walk:** a hit by pitch, or a walk on exactly four pitches. In Superstars Off, 78% of these were a hit by pitch on the very first pitch. Everything else counts as pitching to him.
- **Cost in runs:** runs scored in the rest of the inning after a walk, minus what similar spots produce when he is pitched to. Above zero means the walk helped Bowser's team.
- **Similar spots:** the comparison adjusts for outs, runners, score, inning, the next hitter, chemistry on base, stadium and both players' ratings.
- **Cost in win chance:** the runs that score are turned into win chance using the score and innings left. This counts the shape of the inning, not just the average.
- **Top players:** 38 players with over 100 total games and a win rate of 55% or higher across Superstars Off, Hazards, Superstars On and Big Balla combined, who are known in the community. "Top matchups" means the hitter and the pitcher are both on that list.
- **Everyone else:** grouped by lifetime Glicko rating. Regular players average about 1380, so 1500+ is strong.

The number in parentheses is the margin of error. For example, +0.10 (±0.02) means our best estimate is 0.10, and the real number is very likely between 0.08 and 0.12. An orange number means the walk cost the pitcher, and a green one means it paid off. A gray cell is too loose to lean on: for a gain or loss, the margin is at least as big as the number, so it could be zero. For a plain amount, the margin is at least a third of it.

## What happens when you pitch to him

**Bowser makes an out more than half the time.** Out of 100 times he is pitched to in Superstars Off, he makes about 57 outs, gets 42 hits, and 19 of those hits are home runs. In top matchups it is about 52 outs, 46 or 47 hits and 22 home runs.

| When Bowser is pitched to | Superstars Off | Top matchups | Superstars On | Top matchups | Big Balla | Top matchups |
| --- | --- | --- | --- | --- | --- | --- |
| **Out** | **56.5%** | **51.9%** | **57.5%** | **54.5%** | **55.9%** | **53.4%** |
| Strikeout | 21.4% | 15.3% | 17.8% | 12.6% | 16.4% | 10.9% |
| Out on a ball in play | 35.1% | 36.6% | 39.7% | 41.9% | 39.5% | 42.6% |
| **Hit** | **42.3%** | **46.5%** | **41.9%** | **45.2%** | **42.9%** | **45.8%** |
| Single | 14.5% | 16.3% | 15.9% | 17.3% | 16.0% | 16.0% |
| Double | 8.4% | 7.7% | 8.1% | 7.5% | 7.6% | 7.3% |
| Triple | 0.9% | 0.5% | 1.1% | 1.1% | 1.2% | 0.9% |
| Home run | 18.5% | 22.0% | 16.8% | 19.2% | 18.1% | 21.6% |
| **Later walk or error** | **1.2%** | **1.6%** | **0.6%** | **0.3%** | **1.2%** | **0.8%** |

The biggest difference between top matchups and everyone is strikeouts, 15% against 21% in Superstars Off.

Walk him and he is on base 100% of the time. Pitch to him and he is on base, or has scored, about 44% of the time, or 48% in top matchups. The home run is what scares people, but more than three times out of four it doesn't happen, even in top matchups.

| Superstars Off, when pitched to | Out | Out in top matchups | Home run | Home run in top matchups |
| --- | --- | --- | --- | --- |
| Bases empty | 59.0% | 52.9% | 17.1% | 21.6% |
| Runner on 2nd or 3rd | 53.4% | 50.0% | 19.7% | 22.4% |
| Bases loaded | 50.3% | 49.4% | 22.0% | 24.2% |
| Two outs | 56.9% | 50.8% | 18.0% | 21.6% |

With walks counted, his plate appearances in Superstars Off end like this:

| How it ends | All players | Top matchups |
| --- | --- | --- |
| Walk on purpose | 29.6% | 47.4% |
| Out | 39.7% | 27.3% |
| Hit | 29.7% | 24.5% |
| Later walk or error | 0.9% | 0.9% |

When a top player bats against any pitcher, Bowser makes an out 49.3% of the time and homers 23.5% of the time.

## Stadium by stadium

This is Superstars Off, counting only the times he is pitched to. Strikeouts are part of the outs, and the small remainder is later walks and errors.

| Stadium | Out | Out in top matchups | Strikeout | Single | Double or triple | Home run | Home run in top matchups |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Peach Garden | 62.2% | 58.3% | 21.3% | 17.2% | 16.1% | 3.9% | 4.8% |
| Yoshi Park | 58.7% | 55.7% | 20.0% | 14.4% | 6.8% | 18.8% | 22.2% |
| Mario Stadium | 56.4% | 50.8% | 22.1% | 12.8% | 8.3% | 20.9% | 26.9% |
| DK Jungle | 55.5% | 52.1% | 23.5% | 13.1% | 7.5% | 22.5% | 25.8% |
| Wario Palace | 55.4% | 48.7% | 21.2% | 13.0% | 7.7% | 22.6% | 26.3% |
| Bowser Castle | 50.7% | 45.5% | 20.2% | 17.4% | 9.7% | 20.7% | 25.5% |

- **Peach Garden is a different matchup.** He homers on 4% of these plate appearances, against 19% to 23% elsewhere, and doubles about twice as often. Leaving it out, he makes an out 55.5% of the time and homers 21.0% of the time.
- **Bowser Castle is his best park.** He makes the fewest outs there, mostly because he gets more singles. His home runs are about the same as at the other parks.
- **In top matchups he makes an out less than half the time at Bowser Castle and Wario Palace.** Leaving out Peach Garden, top matchups come to 50.7% outs and 25.2% home runs.

<!-- color: 4 5 6 7, fewer is better -->

| Stadium | Walked | Walked in top matchups | Cost, runs | Runs in top matchups | Cost, win chance | Win chance in top matchups |
| --- | --- | --- | --- | --- | --- | --- |
| Peach Garden | 7.9% | 6.4% | +0.24 ± 0.10 | +0.22 ± 0.31 | +2.3 ± 0.9 | +1.4 ± 3.8 |
| Yoshi Park | 27.1% | 40.4% | +0.14 ± 0.05 | +0.19 ± 0.11 | +1.6 ± 0.5 | +2.0 ± 1.0 |
| Mario Stadium | 31.8% | 55.0% | +0.13 ± 0.04 | +0.12 ± 0.10 | +1.4 ± 0.3 | +1.4 ± 0.9 |
| Wario Palace | 34.3% | 53.0% | +0.10 ± 0.05 | +0.14 ± 0.10 | +1.4 ± 0.4 | +1.7 ± 1.0 |
| DK Jungle | 36.1% | 56.5% | +0.07 ± 0.06 | +0.16 ± 0.11 | +1.1 ± 0.5 | +1.4 ± 0.9 |
| Bowser Castle | 32.7% | 51.2% | +0.05 ± 0.05 | +0.05 ± 0.10 | +1.3 ± 0.4 | +1.2 ± 1.0 |

Across all players, walks cost the most where he makes the most outs, and the least at Bowser Castle and DK Jungle. No stadium shows walks saving runs overall. The gaps between neighboring stadiums are within the margins, but the one between Peach Garden and Bowser Castle is not.

In top matchups he is walked more than half the time in four of the six stadiums, and almost never at Peach Garden. Those costs are too close to rank, and Peach Garden has only 113 walks behind it.

## Contact quality matters most

This looks at what each swing turned into by how well he hit it: 43,613 fair balls Bowser hit in Superstars Off with a charge swing, against teams with a wall jumper in right field. His nice contact zone is large, so contact quality says where in it the ball was. 100% is right next to perfect, and 0% is right next to sour.

| Contact | Home run | Double or triple | Single | Caught | Wall jump catch | Other out |
| --- | --- | --- | --- | --- | --- | --- |
| Sour | 0.0% | 1.4% | 1.7% | 96.5% | 0.0% | 0.5% |
| Barely nice (0% to 20%) | 7.3% | 11.5% | 20.0% | 53.7% | 5.0% | 2.3% |
| Nice, 20% to 40% | 16.4% | 13.7% | 20.4% | 41.8% | 5.3% | 2.3% |
| Nice, 40% to 60% | 26.1% | 12.8% | 19.6% | 36.4% | 3.0% | 2.1% |
| Nice, 60% to 80% | 33.4% | 12.0% | 19.4% | 31.3% | 2.0% | 1.9% |
| Nice, 80% to 100% | 35.7% | 12.4% | 19.4% | 29.9% | 0.6% | 2.0% |
| Perfect | 83.7% | 3.9% | 3.3% | 9.0% | 0.1% | 0.0% |
| Nice, off the end of the bat | 26.7% | 12.2% | 19.5% | 37.4% | 1.9% | 2.3% |

The same in top matchups:

| Contact, top matchups | Home run | Double or triple | Single | Caught | Wall jump catch | Other out |
| --- | --- | --- | --- | --- | --- | --- |
| Sour | 0.0% | 0.7% | 0.5% | 98.0% | 0.0% | 0.7% |
| Barely nice (0% to 20%) | 5.8% | 10.9% | 20.1% | 54.0% | 6.4% | 2.7% |
| Nice, 20% to 40% | 16.1% | 10.4% | 21.7% | 39.3% | 9.7% | 2.7% |
| Nice, 40% to 60% | 25.8% | 12.4% | 21.0% | 33.2% | 5.6% | 2.0% |
| Nice, 60% to 80% | 36.0% | 8.9% | 19.6% | 30.3% | 3.3% | 1.9% |
| Nice, 80% to 100% | 43.2% | 11.3% | 19.6% | 23.2% | 0.8% | 1.9% |
| Perfect | 89.0% | 4.1% | 2.7% | 4.1% | 0.0% | 0.0% |
| Nice, off the end of the bat | 29.9% | 10.4% | 19.9% | 33.4% | 4.1% | 2.4% |

- **"Nice" covers a lot of ground.** From the bottom of the zone to the top, home runs go from 7% to 36%, and catches from 54% to 30%.
- **Singles, doubles and triples barely move.** Worse contact turns home runs into catches, not into smaller hits.
- **Wall jumps come on the lower half of nice contact.** Those balls carry to the wall but not over it. Near perfect, they are gone.
- **The end of the bat is not weak contact.** He homers on 27% of those, almost four times as often as on barely nice contact. The low end of the nice zone and sour contact are both on the inside, near his hands. The end of the bat runs out before the quality gets that low.

### Wall jumps by stadium

This is the share of fair balls caught off the wall at each level, for all players.

| Stadium | Barely nice (0% to 20%) | Nice, 20% to 60% | Nice, 60% to 100% | End of the bat |
| --- | --- | --- | --- | --- |
| Bowser Castle | 10.4% | 5.5% | 0.9% | 1.3% |
| Mario Stadium | 7.4% | 5.5% | 0.7% | 1.2% |
| Wario Palace | 6.0% | 3.7% | 0.8% | 1.7% |
| DK Jungle | 4.4% | 4.2% | 0.9% | 1.3% |
| Yoshi Park | 0.2% | 4.9% | 2.3% | 4.2% |
| Peach Garden | 0.0% | 0.3% | 2.1% | 1.5% |

And the home runs on those same balls:

| Stadium | Barely nice (0% to 20%) | Nice, 20% to 60% | Nice, 60% to 100% | End of the bat |
| --- | --- | --- | --- | --- |
| Bowser Castle | 6.2% | 24.8% | 36.4% | 30.0% |
| Mario Stadium | 7.6% | 27.0% | 38.9% | 29.4% |
| Wario Palace | 14.4% | 28.0% | 37.6% | 31.6% |
| DK Jungle | 14.1% | 27.3% | 40.7% | 34.0% |
| Yoshi Park | 1.0% | 14.7% | 41.7% | 27.0% |
| Peach Garden | 0.0% | 0.3% | 8.2% | 5.5% |

**Bowser Castle and Mario Stadium get the most out of bad contact.** At Bowser Castle a barely nice ball is more likely to be caught off the wall than to leave the park. At Yoshi Park and Peach Garden those balls die before the wall, so the wall jumps come on better contact.

## Chemistry on base

Chemistry counts when a runner has 90 or more with Bowser. This compares him with runners on base, with and without one of those, when he is pitched to in Superstars Off.

<figure class="dumb"><figcaption>Bowser with runners on, with and without good chemistry on base (Superstars Off)</figcaption><p class="key"><i class="dot off"></i>No good chemistry <i class="dot on"></i>Good chemistry</p><div class="panels"><div class="panel"><p class="pt">Makes an out</p><p class="pg">Every time he is pitched to</p><div class="dr"><span>All players</span><div class="track"><i class="bar" style="left:76.31%;width:9.54%"></i><i class="dot off" style="left:85.85%" title="All players, no good chemistry: 55.8%"></i><b class="r" style="left:85.85%">56%</b><i class="dot on" style="left:76.31%" title="All players, good chemistry: 49.6%"></i><b class="l" style="left:76.31%">50%</b></div></div><div class="dr"><span>Top matchups</span><div class="track"><i class="bar" style="left:70.15%;width:11.08%"></i><i class="dot off" style="left:81.23%" title="Top matchups, no good chemistry: 52.8%"></i><b class="r" style="left:81.23%">53%</b><i class="dot on" style="left:70.15%" title="Top matchups, good chemistry: 45.6%"></i><b class="l" style="left:70.15%">46%</b></div></div><p class="pg">Fair balls, by contact quality</p><div class="dr"><span>Nice, 0–20%</span><div class="track"><i class="bar" style="left:74.92%;width:20.62%"></i><i class="dot off" style="left:95.54%" title="Nice, 0–20%, no good chemistry: 62.1%"></i><b class="r" style="left:95.54%">62%</b><i class="dot on" style="left:74.92%" title="Nice, 0–20%, good chemistry: 48.7%"></i><b class="l" style="left:74.92%">49%</b></div></div><div class="dr"><span>Nice, 20–40%</span><div class="track"><i class="bar" style="left:59.38%;width:16.92%"></i><i class="dot off" style="left:76.31%" title="Nice, 20–40%, no good chemistry: 49.6%"></i><b class="r" style="left:76.31%">50%</b><i class="dot on" style="left:59.38%" title="Nice, 20–40%, good chemistry: 38.6%"></i><b class="l" style="left:59.38%">39%</b></div></div><div class="dr"><span>Nice, 40–60%</span><div class="track"><i class="bar" style="left:53.38%;width:9.08%"></i><i class="dot off" style="left:62.46%" title="Nice, 40–60%, no good chemistry: 40.6%"></i><b class="r" style="left:62.46%">41%</b><i class="dot on" style="left:53.38%" title="Nice, 40–60%, good chemistry: 34.7%"></i><b class="l" style="left:53.38%">35%</b></div></div><div class="dr"><span>Nice, 60–80%</span><div class="track"><i class="bar" style="left:48.15%;width:4.00%"></i><i class="dot off" style="left:52.15%" title="Nice, 60–80%, no good chemistry: 33.9%"></i><b class="r" style="left:52.15%">34%</b><i class="dot on" style="left:48.15%" title="Nice, 60–80%, good chemistry: 31.3%"></i><b class="l" style="left:48.15%">31%</b></div></div><div class="dr"><span>Nice, 80–100%</span><div class="track"><i class="bar" style="left:42.92%;width:7.23%"></i><i class="dot off" style="left:50.15%" title="Nice, 80–100%, no good chemistry: 32.6%"></i><b class="r" style="left:50.15%">33%</b><i class="dot on" style="left:42.92%" title="Nice, 80–100%, good chemistry: 27.9%"></i><b class="l" style="left:42.92%">28%</b></div></div></div><div class="panel"><p class="pt">Home run</p><p class="pg">Every time he is pitched to</p><div class="dr"><span>All players</span><div class="track"><i class="bar" style="left:28.31%;width:7.69%"></i><i class="dot off" style="left:28.31%" title="All players, no good chemistry: 18.4%"></i><b class="l" style="left:28.31%">18%</b><i class="dot on" style="left:36.00%" title="All players, good chemistry: 23.4%"></i><b class="r" style="left:36.00%">23%</b></div></div><div class="dr"><span>Top matchups</span><div class="track"><i class="bar" style="left:32.00%;width:9.54%"></i><i class="dot off" style="left:32.00%" title="Top matchups, no good chemistry: 20.8%"></i><b class="l" style="left:32.00%">21%</b><i class="dot on" style="left:41.54%" title="Top matchups, good chemistry: 27.0%"></i><b class="r" style="left:41.54%">27%</b></div></div><p class="pg">Fair balls, by contact quality</p><div class="dr"><span>Nice, 0–20%</span><div class="track"><i class="bar" style="left:9.69%;width:12.46%"></i><i class="dot off" style="left:9.69%" title="Nice, 0–20%, no good chemistry: 6.3%"></i><b class="l" style="left:9.69%">6%</b><i class="dot on" style="left:22.15%" title="Nice, 0–20%, good chemistry: 14.4%"></i><b class="r" style="left:22.15%">14%</b></div></div><div class="dr"><span>Nice, 20–40%</span><div class="track"><i class="bar" style="left:24.00%;width:15.38%"></i><i class="dot off" style="left:24.00%" title="Nice, 20–40%, no good chemistry: 15.6%"></i><b class="l" style="left:24.00%">16%</b><i class="dot on" style="left:39.38%" title="Nice, 20–40%, good chemistry: 25.6%"></i><b class="r" style="left:39.38%">26%</b></div></div><div class="dr"><span>Nice, 40–60%</span><div class="track"><i class="bar" style="left:38.77%;width:12.15%"></i><i class="dot off" style="left:38.77%" title="Nice, 40–60%, no good chemistry: 25.2%"></i><b class="l" style="left:38.77%">25%</b><i class="dot on" style="left:50.92%" title="Nice, 40–60%, good chemistry: 33.1%"></i><b class="r" style="left:50.92%">33%</b></div></div><div class="dr"><span>Nice, 60–80%</span><div class="track"><i class="bar" style="left:51.38%;width:0.62%"></i><i class="dot off" style="left:51.38%" title="Nice, 60–80%, no good chemistry: 33.4%"></i><b class="l" style="left:51.38%">33%</b><i class="dot on" style="left:52.00%" title="Nice, 60–80%, good chemistry: 33.8%"></i><b class="r" style="left:52.00%">34%</b></div></div><div class="dr"><span>Nice, 80–100%</span><div class="track"><i class="bar" style="left:54.62%;width:4.77%"></i><i class="dot off" style="left:54.62%" title="Nice, 80–100%, no good chemistry: 35.5%"></i><b class="l" style="left:54.62%">36%</b><i class="dot on" style="left:59.38%" title="Nice, 80–100%, good chemistry: 38.6%"></i><b class="r" style="left:59.38%">39%</b></div></div></div></div></figure>

| When pitched to, runners on | Out | Hit | Home run |
| --- | --- | --- | --- |
| No good chemistry | 55.8% | 42.6% | 18.4% |
| Good chemistry | 49.6% | 49.0% | 23.4% |
| No good chemistry, top matchups | 52.8% | 45.4% | 20.8% |
| Good chemistry, top matchups | 45.6% | 52.6% | 27.0% |

Comparing the same hitter with the same runners and outs gives nearly the same answer: 6.3 ± 1.7 points fewer outs and 5.0 ± 1.3 points more home runs. In top matchups it is 5.2 ± 4.0 fewer outs and 5.5 ± 4.1 more home runs.

**With good chemistry on base, Bowser making an out more than half the time stops being true.** It is about even across all players, and he is on the winning side of it in top matchups.

Chemistry helps his weak contact the most. It adds power rather than better contact, so balls that would have died now carry:

| With runners on | Out, no chemistry | Out, chemistry | Home run, no chemistry | Home run, chemistry |
| --- | --- | --- | --- | --- |
| Sour | 97.0% | 96.7% | 0.0% | 0.0% |
| Barely nice (0% to 20%) | 62.1% | 48.7% | 6.3% | 14.4% |
| Nice, 20% to 40% | 49.6% | 38.6% | 15.6% | 25.6% |
| Nice, 40% to 60% | 40.6% | 34.7% | 25.2% | 33.1% |
| Nice, 60% to 80% | 33.9% | 31.3% | 33.4% | 33.8% |
| Nice, 80% to 100% | 32.6% | 27.9% | 35.5% | 38.6% |

By stadium, when he is pitched to with runners on:

| Stadium | Out, no chemistry | Out, chemistry | Home run, no chemistry | Home run, chemistry |
| --- | --- | --- | --- | --- |
| Peach Garden | 62.1% | 52.2% | 3.5% | 7.9% |
| Yoshi Park | 58.1% | 50.7% | 18.5% | 25.3% |
| Mario Stadium | 56.0% | 49.7% | 20.8% | 26.4% |
| DK Jungle | 54.9% | 51.2% | 22.5% | 26.5% |
| Wario Palace | 54.5% | 48.5% | 22.1% | 28.5% |
| Bowser Castle | 50.1% | 44.8% | 20.5% | 27.5% |

**It also changes what a walk costs.** With good chemistry on base a walk costs about nothing in runs, −0.03 ± 0.06. With runners on and no good chemistry it costs +0.11 ± 0.04. Pitchers barely react: they walk him 34% of the time either way, and 56% against 52% in top matchups. Top matchups alone have too few walks to separate the two costs.

In Superstars On and Big Balla the effect points the same way, 4 and 8 points fewer outs, but only Big Balla's is bigger than its margin.

## The average walk is a mistake

<!-- color: 4 5 6 7, fewer is better -->

| Superstars Off | Walked | Walked in top matchups | Cost, runs | Runs in top matchups | Cost, win chance | Win chance in top matchups |
| --- | --- | --- | --- | --- | --- | --- |
| Bowser | 29.6% | 47.4% | +0.10 ± 0.02 | +0.13 ± 0.05 | +1.4 ± 0.2 | +1.5 ± 0.4 |
| Petey | 7.4% | 7.9% | +0.29 ± 0.04 | +0.18 ± 0.07 | +2.1 ± 0.4 | +1.7 ± 0.7 |

The outs explain why. A walk turns a better than even chance of an out into a certain runner.

## Skill level: top players walk him most

<!-- color: 4 5, fewer is better -->

| Hitter and pitcher | Plate appearances | Walked | Cost, runs | Cost, win chance |
| --- | --- | --- | --- | --- |
| Both under 1500 | 27,749 | 20.5% | +0.11 ± 0.04 | +1.4 ± 0.4 |
| Both 1500 to 1699 | 5,663 | 33.7% | +0.10 ± 0.08 | +1.3 ± 0.8 |
| Both top players | 19,909 | 47.4% | +0.13 ± 0.05 | +1.5 ± 0.4 |

Top players walk Bowser more than twice as often as players under 1500 do, and the price per walk is about the same. That makes the habit more expensive for them, because they do it so much more.

As a tougher check, we compared walks and non-walks inside the same game, so the hitter, pitcher and day are identical. In top matchups a walk still cost +0.08 ± 0.06 runs and +1.3 ± 0.6 points of win chance. The size is less certain than the direction: somewhere around 0.08 to 0.13 runs. If we count only the very highest ratings (both players 1700+), the estimates run from +0.02 to +0.09 runs, so the very best may lose less. No version shows walks saving runs on average.

The gap between the two players matters more than their level:

<!-- color: 3 4, fewer is better -->

| Pitcher compared with hitter | Walked | Cost, runs | Cost, win chance |
| --- | --- | --- | --- |
| 200+ points better | 24.6% | +0.04 ± 0.04 | +0.5 ± 0.4 |
| Within 100 points | 33.8% | +0.08 ± 0.03 | +1.5 ± 0.3 |
| 200+ points worse | 27.6% | +0.21 ± 0.06 | +1.8 ± 0.4 |

The weaker pitcher has the most reason to fear Bowser, yet pays the most for walking him. The likely reason is that the hitters behind Bowser also do damage against a weaker pitcher.

## Outs decide it

This is where the average hides the real answer.

<!-- color: 4 5, fewer is better -->

| Situation | Walked | Walked in top matchups | Cost, runs | Cost in top matchups |
| --- | --- | --- | --- | --- |
| Nobody out | 25% | 41% | +0.21 ± 0.05 | +0.30 ± 0.09 |
| One out | 30% | 47% | +0.14 ± 0.04 | +0.14 ± 0.07 |
| Two outs | 37% | 58% | −0.06 ± 0.04 | −0.08 ± 0.07 |
| Two outs, 1st open, runner on 2nd or 3rd | 39% | 65% | −0.17 ± 0.10 | −0.28 ± 0.24 |
| Bases loaded, nobody or one out | 19% | 33% | +0.41 ± 0.19 | +0.17 ± 0.34 |
| Bases loaded, two outs | 19% | 40% | +0.53 ± 0.19 | +0.58 ± 0.29 |

The first three rows leave out bases loaded. The fourth row is part of the third.

- **Walks only pay off with two outs.** One more out ends the inning, so the extra runner matters less. Top players see about the same benefit as everyone else.
- **Nobody out is the worst common spot.** Top pitchers still walk him 41% of the time there, and each one costs 0.30 runs.
- **Two thirds of top-level walks come with nobody or one out.**
- **Bases loaded is a bad walk overall.** At the top level it is clearly bad with two outs. With nobody or one out there are only 188 such walks, too few to settle the run cost.

In late and close spots (last three innings, within two runs), a walk costs 3.4 ± 0.8 points of win chance across all players and 3.7 ± 1.9 in top matchups.

## Who bats next

<!-- color: 4 5, fewer is better -->

| Next hitter | Bowser walked | Walked in top matchups | Cost, runs | Cost in top matchups |
| --- | --- | --- | --- | --- |
| Any Bro | 17% | 21% | +0.30 ± 0.06 | +0.24 ± 0.17 |
| Toadsworth | 35% | too few | +0.12 ± 0.15 | too few |
| Birdo | 37% | 48% | +0.11 ± 0.05 | +0.09 ± 0.09 |
| DK | 43% | 52% | +0.10 ± 0.05 | +0.13 ± 0.07 |
| Mario | 34% | 45% | +0.09 ± 0.08 | +0.15 ± 0.14 |
| Petey | 20% | too few | +0.08 ± 0.10 | too few |
| Magikoopa | 40% | 58% | +0.06 ± 0.07 | +0.14 ± 0.13 |
| Bowser Jr | 30% | too few | +0.03 ± 0.09 | too few |
| Boo | 30% | too few | −0.03 ± 0.11 | too few |
| King Boo | 26% | 48% | −0.06 ± 0.09 | +0.09 ± 0.20 |

Pitchers already avoid walking Bowser in front of a Bro, and across all players they are right: Bros have good chemistry with him, so the walk also powers up the next charge. DK gets less respect. Across all players, pitchers walk Bowser most often in front of him, and it costs them about as much as an average walk. In top matchups they walk him most in front of Magikoopa and DK, and the costs are too close to rank. "Too few" means under 500 plate appearances.

## Who backs him up best

This counts what Bowser and the next hitter produce together, whether Bowser is walked or pitched to. It is in runs per 100 Bowser plate appearances, compared with the average hitter behind him, and adjusts for both players, the situation, the stadium and which other strong hitters are on the team.

<!-- color: 3 4 -->

| Next hitter | Plate appearances | Runs per 100 | In top matchups |
| --- | --- | --- | --- |
| Birdo | 13,507 | +4 ± 2 | +2 ± 3 |
| Toadsworth | 1,310 | +4 ± 5 | too few |
| Any Bro | 25,234 | +4 ± 2 | +3 ± 10 |
| Petey | 7,060 | +3 ± 3 | +13 ± 13 |
| Mario | 4,440 | +3 ± 4 | +7 ± 6 |
| DK | 18,534 | +2 ± 2 | −1 ± 3 |
| Luigi | 1,282 | −2 ± 6 | too few |
| Magikoopa | 6,716 | −2 ± 2 | −1 ± 4 |
| King Boo | 5,175 | −5 ± 3 | −6 ± 8 |
| Yoshi | 1,907 | −6 ± 4 | too few |
| Dry Bones | 958 | −9 ± 6 | too few |
| Boo | 2,976 | −10 ± 4 | too few |
| Bowser Jr | 3,918 | −13 ± 3 | −18 ± 12 |
| Wario | 1,306 | −14 ± 6 | too few |
| Waluigi | 1,153 | −17 ± 5 | too few |

- **There is no single best one.** Birdo, Toadsworth, the Bros, Petey, Mario and DK are too close to separate.
- **They get there in different ways.** Behind Bowser, a Bro or Petey means he gets pitched to: he is walked 17% and 20% of the time. In front of DK he is walked 43% of the time, and DK bats with him on base.
- **The next hitter doesn't change Bowser's own results much.** What he adds in his own plate appearance is within about 5 runs per 100 whoever is behind him. The gaps come from what the next hitter does.
- **In top matchups little is clear.** Bowser Jr is below average there too. Mario and Petey have the highest numbers, but their margins are almost as big.

Superstars On and Big Balla have fewer games. A Bro is the best hitter behind Bowser in both, +8 ± 5 in Superstars On and +10 ± 7 in Big Balla, and King Boo is close in Superstars On at +7 ± 7. Bowser Jr is the worst in Superstars On, −14 ± 8.

## Petey is an even worse walk

Petey is walked far less, but each walk costs almost three times as much as a Bowser walk. In top matchups he is walked 7.9% of the time, and the cost is +0.18 ± 0.07 runs and +1.7 ± 0.7 points of win chance. Even two outs doesn't rescue it: +0.11 ± 0.04 runs across all players. We found no common situation in Superstars Off where walking Petey clearly pays.

## Superstars On and Big Balla

The heavies here are Bowser, Petey, the Bros, King Boo, DK and Pianta. Pianta isn't really a heavy in Superstars Off, but is in these two modes.

<!-- color: 5 6 7 8, fewer is better -->

| Mode | Hitter | Walked | Walked in top matchups | Cost, runs | Runs in top matchups | Cost, win chance | Win chance in top matchups |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Superstars On | Bowser | 8.1% | 6.3% | +0.21 ± 0.11 | +0.07 ± 0.24 | +1.8 ± 1.2 | −0.5 ± 3.3 |
| Superstars On | Petey | 4.3% | 3.3% | +0.35 ± 0.17 | +0.30 ± 0.40 | +3.1 ± 1.7 | +2.9 ± 4.6 |
| Superstars On | Pianta | 2.5% | 3.0% | +0.49 ± 0.28 | +0.59 ± 0.41 | +5.2 ± 2.3 | +7.3 ± 6.5 |
| Superstars On | All six heavies | 3.7% | 3.3% | +0.27 ± 0.08 | +0.19 ± 0.17 | +2.3 ± 0.7 | +1.8 ± 1.7 |
| Big Balla | Bowser | 16.6% | 7.7% | +0.04 ± 0.10 | +0.14 ± 0.34 | +0.1 ± 0.9 | +0.8 ± 3.4 |
| Big Balla | Petey | 6.6% | 3.9% | +0.21 ± 0.14 | +0.12 ± 0.36 | +0.7 ± 1.5 | −0.4 ± 4.0 |
| Big Balla | Pianta | 2.5% | 1.8% | +0.27 ± 0.24 | −0.20 ± 0.43 | +1.2 ± 2.0 | −2.2 ± 3.7 |
| Big Balla | All six heavies | 6.7% | 3.5% | +0.10 ± 0.06 | +0.10 ± 0.16 | +0.8 ± 0.6 | +0.8 ± 1.6 |

Superstars On follows the same pattern as Superstars Off. A likely reason is that lineups with superstars are deeper, so the next hitter is dangerous too. In Big Balla, walking Bowser is close to break-even.

Top matchups have few walks in these modes, the opposite of Superstars Off, so most of those numbers can't say anything on their own. All six heavies together, a walk still costs runs in Superstars On, and Big Balla isn't clear.

When both players are under 1500, the six heavies are walked 4.1% of the time in Superstars On, at a cost of +0.42 ± 0.21 runs. In Big Balla they are walked 13.4% of the time, at +0.04 ± 0.07 runs.

## Limits

- Walks aren't handed out at random. We adjust for the situation and both ratings, and the same-game check agrees, but a pitcher may walk him for reasons the data can't see, such as struggling that day.
- We can't see intent. A few of these walks were accidents, and some attempts to hit him were swung at and count as pitching to him. Counting only first-pitch hit by pitches gives the same cost (+0.10 runs).
- Contact quality is measured on fair balls only, so that section leaves out swings that miss or go foul.
- The next hitter and situation tables cut the data finely, so read the small differences loosely.

## Biggest takeaways

- **Bowser makes an out more than half the time he is pitched to.** It's 57% in Superstars Off, and still 52% when both players are top players.
- **The average walk helps his team.** It costs the pitcher about 0.10 runs, or 0.13 between top players, who walk him 47% of the time.
- **Outs decide it.** Leaving out bases loaded, a walk costs 0.21 runs with nobody out and saves 0.06 with two outs.
- **Contact quality is what separates a home run from an out.** Barely nice contact leaves the park 7% of the time, and perfect contact 84%.
- **Good chemistry on base changes the matchup.** His outs drop from 56% to 50%, and a walk then costs about nothing.

You can try the decision yourself on real at-bats in [Walk or pitch to Bowser?](https://vicklessfalcon.github.io/walk_or_pitch/)
