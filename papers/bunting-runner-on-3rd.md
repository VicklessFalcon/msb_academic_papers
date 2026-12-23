---
title: Does bunting with a runner on 3rd pay off?
date: 2026-12-22
characters: Toadette, Diddy, Dixie, Yoshi, Noki, Waluigi
order: 11
modes: Superstars Off, Superstars On, Big Balla
summary: With a runner on 3rd and under two outs in Superstars Off, a bunt attempt adds about 0.10 runs compared with swinging, even after counting the misses and fouls. It lifts the chance of scoring at least once from 70% to 79%, and it doesn't cost extra outs. Between top players the extra runs disappear. The bunt still scores at least one run more often, but it also makes more outs, so the two choices come out even. A bunt also cuts double plays in half, including the runner getting doubled off at 3rd, which mostly happens to left-handed hitters. Captains and Magikoopa don't gain from bunting, likely because they give up a star swing.
---

## The question

A bunt with a runner on 3rd often scores the run, but it can hand the pitcher an out. Swinging has its own risk: a ball caught at third base can double off the runner. That sounds a lot like walking Bowser: a safe-looking choice that might cost more than it's worth. We wanted to know whether players bunt too much here.

## Data and method

We used ranked and tournament games with complete pitch logs from the Project Rio database, March 2023 to December 2026. With a runner on 3rd and nobody or one out, that gives 11,641 bunt attempts in Superstars Off, 533 in Superstars On and 538 in Big Balla.

- **Bunt attempt:** every bunt that touched the ball, plus the ones that missed. The game doesn't log a missed bunt, but it leaves a trace: a pitch outside the zone that nobody swung at and still counted as a strike.
- **Value of a bunt:** what happened in the rest of the inning after a bunt attempt, minus what similar spots give when the hitter swings on that pitch. Above zero means the bunt helped the hitter's team.
- **Similar spots:** the comparison adjusts for outs, runners, count, score, inning, hitter, next hitter, pitcher, runner speed, stars, chemistry on base, stadium and both players' ratings.
- **Win chance:** the runs that score are turned into win chance using the score and innings left.
- **Top players:** 38 players with over 100 total games and a win rate of 55% or higher across Superstars Off, Hazards, Superstars On and Big Balla combined, who are known in the community. "Top matchups" means the hitter and the pitcher are both on that list.

The number in parentheses is the margin of error. For example, +0.10 (±0.04) means our best estimate is 0.10, and the real number is very likely between 0.06 and 0.14. A green number means the bunt helped the hitter's team, and an orange one means it hurt. Some tables and columns have no color because every clear result in them points the same way. A gray cell is too loose to lean on, because the margin is at least as big as the number.

Everything below is nobody or one out unless it says otherwise.

## How often players bunt

In Superstars Off, 8.7% of plate appearances with a runner on 3rd have a bunt attempt, and 9.3% in top matchups. Top players differ a lot: one of them bunts in 0.3% of these spots and another in 24%.

## What happens on a bunt attempt

| Result of the attempt | Superstars Off | Top matchups | Superstars On | Big Balla |
| --- | --- | --- | --- | --- |
| **Run scores** | **52.9%** | **51.9%** | **58.0%** | **50.6%** |
| Everyone safe | 24.2% | 14.4% | 33.4% | 25.1% |
| One out | 28.7% | 37.5% | 24.6% | 25.5% |
| **Out, no run** | **10.7%** | **12.2%** | **7.5%** | **13.2%** |
| On the ground | 6.8% | 7.8% | 5.4% | 8.7% |
| Popped up and caught | 3.9% | 4.4% | 2.1% | 4.5% |
| **Double play** | **4.3%** | **3.7%** | **3.4%** | **4.9%** |
| **Strike** | **31.2%** | **31.2%** | **30.7%** | **30.5%** |
| Missed | 17.6% | 19.4% | 16.3% | 14.9% |
| Fouled | 9.6% | 8.7% | 9.9% | 7.4% |
| Strikeout, missed or fouled | 4.0% | 3.1% | 4.5% | 8.2% |
| **Everyone safe, no run** | **1.0%** | **1.0%** | **0.4%** | **0.9%** |

- **About half of all attempts score the run right away.** Three in ten are a strike and nothing else, or a strikeout.
- **Top matchups score the run just as often, but the defense gets an out for it.** Everyone is safe on 14% of attempts there, against 24% across all players.

## Bunting compared with swinging

These are the same spots, bunting against swinging, in Superstars Off:

| Result | Swing | Top matchups | Bunt | Top matchups |
| --- | --- | --- | --- | --- |
| Average runs, rest of the inning | 1.60 | 1.63 | 1.70 | 1.63 |
| At least one run scores | 69.5% | 69.9% | 78.9% | 79.5% |
| Two or more score | 38.2% | 39.2% | 39.1% | 37.8% |
| Three or more score | 22.4% | 23.2% | 22.2% | 20.7% |
| A run scores in this plate appearance | 51.3% | 50.5% | 65.6% | 64.6% |
| Outs made in this plate appearance | 0.79 | 0.80 | 0.79 | 0.88 |

And the differences with their margins:

<!-- color: 2 3 -->

| Bunt compared with swing | Superstars Off | Top matchups |
| --- | --- | --- |
| Runs | +0.10 ± 0.04 | 0.00 ± 0.08 |
| Chance of at least one run, points | +9.3 ± 0.9 | +9.6 ± 2.1 |
| Chance of two or more, points | +0.9 ± 1.1 | −1.3 ± 2.1 |
| Chance of three or more, points | −0.3 ± 0.9 | −2.5 ± 1.8 |
| Win chance, points | +1.0 ± 0.3 | +0.4 ± 0.6 |

- **Bunting doesn't give up more outs overall.** Swinging makes just as many, 0.79 per plate appearance.
- **In top matchups it does.** A bunt costs 0.08 (±0.03) more outs than swinging. That cancels the runs it scores.
- **It doesn't kill the big inning.** The chance of two or more runs is about the same either way, at both levels. In top matchups the chance of three or more may drop a little.
- **The win chance says the same.** It's about a point better across all players and even in top matchups.

Two tougher checks agree. Comparing bunts and swings by the same team in the same game gives +0.06 (±0.03) runs for all players and −0.04 (±0.07) in top matchups. Comparing each hitter's own bunts and swings gives +0.08 (±0.04) and 0.00 (±0.10).

## The double play at 3rd

There is another reason to bunt. When the third baseman catches a fair ball in the air with a runner on 3rd, the base is right there, and about 6 times in 10 the runner is doubled off. This compares how often it happens by the end of the plate appearance, in the same spots:

| How often it happens | Swing | Top matchups | Bunt | Top matchups |
| --- | --- | --- | --- | --- |
| Any double play | 12.9% | 13.0% | 6.5% | 5.8% |
| Runner on 3rd doubled off at the base | 4.8% | 5.8% | 2.7% | 2.2% |
| That one, caught by the third baseman | 3.1% | 4.6% | 0.6% | 0.8% |

- **A bunt cuts all double plays in half.** That is why the outs come out even overall: bunts trade some double plays for single outs.
- **It also cuts the double play at 3rd,** from 4.8% to 2.7%, and from 5.8% to 2.2% in top matchups. Popped-up bunts still cause some, mostly caught by the pitcher.
- **It explains part of the bunt's value, but not most of it.** Getting doubled off at 3rd costs about 1.1 runs compared with a play that makes one out. Avoiding it is worth roughly 2 runs per 100 bunts, out of a total gain of about 10. All double plays together are worth roughly 7, but bunts give some of that back in extra single outs.

**It is mostly a left-handed problem.**

| Hitter's side | Doubled off at 3rd, swinging | Doubled off at 3rd, bunting | Bunt value in runs | Bunt value in runs, top matchups | At least one run, points |
| --- | --- | --- | --- | --- | --- |
| Left-handed | 5.4% | 2.6% | +0.12 ± 0.04 | +0.03 ± 0.08 | +9.7 ± 1.0 |
| Right-handed | 3.2% | 3.1% | +0.03 ± 0.08 | −0.10 ± 0.15 | +8.1 ± 2.0 |

Bunting lowers the risk for lefties and doesn't change it for righties. It also pays more for lefties across all players, though the gap between the two sides is within the margins. When the same player uses the same character from both sides, the left side gets the runner doubled off 1.5 (±0.5) points more often. Lefties bunt more too, in 9.6% of these plate appearances against 6.3% for righties.

These hitters get the runner doubled off at 3rd most often when they swing. All of them are batting left-handed, and most are among the ones who bunt the most:

| Left-handed hitter | Swinging plate appearances | Any double play | Doubled off at 3rd | Doubled off at 3rd in top matchups |
| --- | --- | --- | --- | --- |
| Dixie | 1,017 | 14.2% | 8.5% | too few |
| Noki | 3,354 | 14.9% | 7.9% | 10.4% |
| Waluigi | 5,478 | 17.2% | 7.8% | 11.5% |
| Paratroopa | 831 | 18.5% | 6.6% | too few |
| Diddy | 1,112 | 13.8% | 6.0% | too few |
| Magikoopa | 6,506 | 12.5% | 5.3% | 7.5% |
| Boo | 6,153 | 13.9% | 5.2% | 5.8% |
| Yoshi | 5,126 | 11.5% | 4.5% | 5.6% |
| Luigi | 4,421 | 9.3% | 4.1% | 4.2% |

"Too few" means under 300. The power hitters rarely do it: Petey, the Bros and Bowser are all at about 1% from the left side.

**Magikoopa at third base makes it more common.** The runner is doubled off 1.4 (±0.3) points more often than with other third basemen, for the same pitching player and the same hitters. Players don't bunt any more often because of it, 8.5% against 8.6%.

## Skill level: the gain fades for top hitters

<!-- color: 3- 5 6 -->

| Who is a top player | Bunt attempts | Extra outs | At least one run, points | Runs | Win chance, points |
| --- | --- | --- | --- | --- | --- |
| Neither is a top player | 5,464 | −0.07 ± 0.02 | +10.6 ± 1.3 | +0.16 ± 0.05 | +1.5 ± 0.5 |
| Only the pitcher is | 1,389 | +0.03 ± 0.04 | +9.9 ± 2.7 | +0.15 ± 0.08 | +0.5 ± 0.8 |
| Only the hitter is | 2,238 | +0.04 ± 0.03 | +7.2 ± 1.9 | +0.09 ± 0.10 | +0.5 ± 0.7 |
| Both are | 2,550 | +0.08 ± 0.03 | +9.6 ± 2.1 | 0.00 ± 0.08 | +0.4 ± 0.6 |

**The gain is clear when the hitter isn't a top player, whoever is pitching.** The chance of scoring at least once goes up in every group, by 7 to 11 points. What changes is the outs.

Two things work against the bunt at the top:

- **Top defenses get the out.** When neither is a top player, everyone is safe on 46% of bunts in play. When a top player is pitching, that drops to 24%, and it's 22% in top matchups.
- **Top hitters have a better swing to give up.** Hitters outside the list score far less when they swing against a top player, so the bunt still pays for them even with the extra outs.

Taking over the pitcher with Y goes with better results for the defense. On bunts hit in the same direction with the same outs and runners, the run scored 12 points less often (±3) when the defense pressed Y, and 10 points less often (±4) for top players. Part of that is that players press Y on the balls they can reach.

## Outs, runners and count

| Superstars Off | Runs | Runs in top matchups | At least one run, points | At least one run in top matchups |
| --- | --- | --- | --- | --- |
| Nobody out | +0.12 ± 0.08 | +0.07 ± 0.14 | +5.8 ± 1.5 | +4.6 ± 2.9 |
| One out | +0.09 ± 0.04 | −0.03 ± 0.08 | +10.8 ± 1.1 | +11.7 ± 2.4 |
| Runner on 3rd only | +0.14 ± 0.08 | −0.09 ± 0.16 | +9.4 ± 2.5 | +7.7 ± 6.7 |
| 1st and 3rd | +0.11 ± 0.06 | +0.04 ± 0.12 | +10.5 ± 1.4 | +10.6 ± 3.0 |
| 2nd and 3rd | +0.15 ± 0.08 | +0.12 ± 0.14 | +11.3 ± 1.8 | +13.8 ± 3.2 |
| Bases loaded | +0.04 ± 0.07 | −0.13 ± 0.15 | +6.2 ± 1.8 | +4.9 ± 3.6 |
| No strikes | +0.07 ± 0.05 | −0.03 ± 0.09 | +9.2 ± 1.1 | +9.9 ± 2.3 |
| One strike | +0.12 ± 0.06 | +0.03 ± 0.12 | +8.5 ± 1.6 | +9.6 ± 3.2 |
| Two strikes | +0.24 ± 0.10 | +0.16 ± 0.25 | +11.9 ± 2.6 | +6.8 ± 6.3 |

- **Bases loaded is the weakest spot.** A bunt there adds the least to the chance of a run, and nothing clear in runs.
- **Second and third is the strongest of the runner setups in top matchups,** though its margin still reaches zero in runs.
- **Two strikes is the best count for it across all players.** Swinging is much weaker with two strikes, so the bunt gains more even though a miss or a foul is a strikeout.
- **With two outs a bunt is about even,** at +0.03 ± 0.06 runs. It has to be a hit, and top matchups had only 30 tries.

## Who is bunting

Every hitter here had at least 250 attempts in Superstars Off. "Too few" means under 90.

<!-- color: 3 4 -->

| Hitter | Bunt attempts | Runs | Runs in top matchups | At least one run, points |
| --- | --- | --- | --- | --- |
| Paratroopa | 279 | +0.26 ± 0.25 | too few | +10.1 ± 6.4 |
| Toadette | 538 | +0.25 ± 0.22 | too few | +10.8 ± 5.3 |
| Waluigi | 1,290 | +0.19 ± 0.11 | +0.09 ± 0.18 | +13.1 ± 2.8 |
| Diddy | 789 | +0.17 ± 0.12 | too few | +10.8 ± 4.0 |
| Boo | 702 | +0.13 ± 0.15 | +0.03 ± 0.22 | +13.7 ± 3.2 |
| Noki | 1,051 | +0.13 ± 0.12 | +0.09 ± 0.21 | +10.7 ± 2.9 |
| Dixie | 783 | +0.11 ± 0.18 | −0.42 ± 0.28 | +10.5 ± 4.0 |
| Peach | 323 | +0.10 ± 0.23 | too few | +9.4 ± 5.2 |
| Yoshi | 1,557 | +0.08 ± 0.10 | −0.01 ± 0.18 | +6.3 ± 2.4 |
| Mario | 353 | −0.03 ± 0.19 | too few | +7.1 ± 5.4 |
| Luigi | 751 | −0.04 ± 0.12 | +0.10 ± 0.23 | +7.6 ± 3.1 |
| Magikoopa | 581 | −0.10 ± 0.15 | −0.36 ± 0.21 | +6.8 ± 3.5 |
| Birdo, captain | 331 | −0.17 ± 0.18 | too few | +4.9 ± 5.5 |

**Captain Birdo and Magikoopa are at the bottom.** Grouping every captain with Magikoopa shows why:

<!-- color: 2 3 4 5 -->

| Superstars Off | Captains and Magikoopa, runs | Two or more runs, points | Everyone else, runs | Two or more runs for everyone else |
| --- | --- | --- | --- | --- |
| All players | −0.04 ± 0.09 | −4.3 ± 2.7 | +0.12 ± 0.04 | +1.6 ± 1.2 |
| Top matchups | −0.17 ± 0.18 | −8.5 ± 5.4 | +0.02 ± 0.08 | −0.3 ± 2.3 |

For captains and Magikoopa, a bunt makes a big inning less likely. The likely reason is the star swing they gave up: against only their slaps and charges, the bunt is worth +0.12 ± 0.10 runs.

## Score and inning

| Superstars Off | Runs | Runs in top matchups | Win chance, points | Win chance in top matchups |
| --- | --- | --- | --- | --- |
| Down 3 or more | +0.17 ± 0.09 | +0.01 ± 0.22 | +0.8 ± 1.0 | −0.8 ± 2.2 |
| Down 1 or 2 | +0.08 ± 0.08 | −0.03 ± 0.15 | +0.3 ± 1.1 | −0.3 ± 2.0 |
| Tied | +0.08 ± 0.07 | +0.04 ± 0.16 | +1.3 ± 0.8 | +0.6 ± 1.8 |
| Up 1 or 2 | +0.09 ± 0.08 | +0.03 ± 0.15 | +1.0 ± 0.4 | +0.6 ± 0.9 |
| Up 3 or more | +0.10 ± 0.06 | −0.04 ± 0.14 | +1.2 ± 0.2 | +1.1 ± 0.5 |
| Late and close | +0.05 ± 0.09 | +0.02 ± 0.17 | +1.1 ± 1.3 | +1.5 ± 2.1 |

Late and close means the last three innings, within two runs. Players bunt more there, on 10% of the pitches they go after, against 6% the rest of the time. It doesn't clearly pay any better.

## Superstars On and Big Balla

| Mode | Bunt attempts | Plate appearances with one | Runs | At least one run, points | Win chance, points |
| --- | --- | --- | --- | --- | --- |
| Superstars Off | 11,641 | 8.7% | +0.10 ± 0.04 | +9.3 ± 0.9 | +1.0 ± 0.3 |
| Superstars On | 533 | 4.7% | +0.20 ± 0.18 | +12.9 ± 3.6 | +1.1 ± 1.2 |
| Big Balla | 538 | 6.9% | +0.04 ± 0.14 | +6.8 ± 4.4 | 0.0 ± 1.3 |

Both raise the chance of at least one run. Superstars On also gains runs, though the margin is almost as big as the gain. Big Balla isn't clear. Top matchups have only 32 attempts in Superstars On and 49 in Big Balla, too few to say anything.

## Limits

- Bunts aren't handed out at random. We adjust for the spot and both ratings, but a player may bunt because of something the data can't see, such as a slow infielder or a pitcher who is hard to hit that day.
- Missed bunts on pitches in the zone look the same as a taken strike, so we can't count them directly. By our estimate there are few. Even at the high end of that estimate, a bunt is still worth +0.07 runs across all players and −0.01 in top matchups.
- Swings are the comparison because a hitter who takes a pitch hasn't committed to either choice. Comparing with every other pitch, takes included, gives the same answer (+0.10 runs, and +0.03 in top matchups).
- The hitter and situation tables cut the data finely, so read small differences loosely.

## Biggest takeaways

- **Across all players, bunting with a runner on 3rd and under two outs pays.** It adds about 0.10 runs and 9 points to the chance of scoring at least once, without making more outs.
- **Between top players it comes out even.** The run still scores more often, but the bunt costs about 0.08 more outs.
- **It cuts double plays in half.** The runner on 3rd gets doubled off at the base on 4.8% of swinging plate appearances and 2.7% with a bunt, and almost all of that drop is for left-handed hitters.
- **Captains and Magikoopa don't gain from it.** Bunting gives up their star swing, and big innings with it.
- **Bases loaded is the weakest spot for it,** at +0.04 (±0.07) runs across all players and −0.13 (±0.15) in top matchups.
