---
title: Who makes the most outs at each position?
date: 2026-12-21
characters: Yoshi, DK, Magikoopa, Toadette, Wario
order: 4
modes: Superstars Off, Superstars On, Big Balla
summary: Yoshi is the best fielder at shortstop, second base and all three outfield spots in Superstars Off, by a wide margin, though rarely used in center or right. At third base DK makes more outs per 9 innings than Magikoopa, but the gap disappears once you adjust for who is playing them, so they are level. Magikoopa is also the best first baseman. Rankings hold up well across skill levels. Wario's low total in left field comes mostly from getting fewer chances, not from bad fielding.
---

## The question

Which characters make the most outs at each position? Outs per 9 innings is the simplest way to answer it: how many outs a character makes at a spot in nine innings there. We wanted to know who leads at each position in each mode, whether the order changes with skill, and whether DK really beats Magikoopa at third.

## Data and method

We used ranked and tournament games from the Project Rio database, March 2023 to December 2026. That is about 49,600 nine-inning games of fielding in Superstars Off, 6,700 in Superstars On and 4,600 in Big Balla.

- **Outs per 9:** outs credited to the first fielder, per nine innings at the position. A double play counts as one out.
- **Adjusted outs per 9:** what a character would make with average players, opponents and stadiums. It's on the same scale as plain outs per 9. Some characters are used more by strong players or against certain lineups, and this removes that.
- **Benchmark:** what the typical character makes at the spot. The next section explains it.
- **Magikoopa:** all four colors are combined.
- **Top players:** 38 players with over 100 total games and a win rate of 55% or higher across Superstars Off, Hazards, Superstars On and Big Balla combined, who are known in the community.

The number in parentheses is the margin of error. For example, +0.10 (±0.02) means our best estimate is 0.10, and the real number is very likely between 0.08 and 0.12. A green number is better than the benchmark and an orange one is worse. A gray cell is too loose to lean on: for a gain or loss, the margin is at least as big as the number, so it could be zero. For a plain amount, the margin is at least a third of it. Pitcher and catcher are left out because they make very few outs.

## The benchmark

A number like 4.13 outs per 9 at second base means little on its own. So every position has a benchmark to compare with: above it is better than typical, below it is worse.

The benchmark is the character in the middle, counting innings. Line up everyone who has played the position from fewest outs per 9 to most, with each character taking up as much room as the innings they played there. The character sitting at the halfway point sets the number. Half of all innings went to someone better or equal, and half to someone worse or equal.

We don't use the plain average because one standout can drag it. In left field in Superstars Off the average is 2.86, pulled up by Yoshi's 3.50. The benchmark is 2.76, which is Green Noki, the most common left fielder. Against the average, Green Noki would look like a weak pick when that is simply what most teams get there.

| Benchmark, outs per 9 | Superstars Off | Top players | Superstars On | Top players | Big Balla | Top players |
| --- | --- | --- | --- | --- | --- | --- |
| 3B | 2.09 | 2.39 | 1.33 | 1.28 | 1.10 | 1.29 |
| SS | 4.30 | 4.30 | 3.68 | 3.39 | 3.67 | 3.54 |
| 2B | 4.13 | 3.99 | 3.18 | 2.81 | 3.49 | 2.97 |
| 1B | 1.09 | 1.19 | 0.76 | 0.66 | 0.76 | 0.75 |
| LF | 2.76 | 2.67 | 3.64 | 4.01 | 3.83 | 4.17 |
| CF | 1.38 | 1.27 | 2.30 | 2.73 | 2.43 | 2.51 |
| RF | 2.82 | 2.89 | 3.30 | 3.72 | 3.77 | 4.01 |

Adjusted outs per 9 has its own benchmark, found the same way. Later tables that cover several modes or skill levels show only the gap to it, so +0.15 means 0.15 more outs per 9 than typical and zero is typical.

## Superstars Off, position by position

These are the ten characters with the most outs per 9 at each spot, sorted by outs per 9 across all players. They need at least 150 nine-inning games there, and 50 for the top players number. The benchmark row sits where it falls in the order. Adjusted outs per 9 covers all players.

### Third base

| 3B | Nine-inning games | Outs per 9 | Top players | Adjusted outs per 9 |
| --- | --- | --- | --- | --- |
| DK | 982 | 2.30 | 2.60 | 2.17 ± 0.11 |
| Magikoopa | 21,053 | 2.20 | 2.39 | 2.17 ± 0.02 |
| Waluigi | 7,472 | 2.09 | 2.25 | 2.00 ± 0.04 |
| **Benchmark** |  | **2.09** | **2.39** | **2.02** |
| King Boo | 10,754 | 2.02 | 2.29 | 2.02 ± 0.03 |
| Birdo | 504 | 1.93 | too few | 2.04 ± 0.13 |
| Paratroopa (Green) | 645 | 1.92 | 2.27 | 1.92 ± 0.11 |
| Wario | 781 | 1.74 | 1.73 | 1.92 ± 0.10 |
| Boo | 1,004 | 1.71 | 2.00 | 1.60 ± 0.09 |
| Bowser | 1,111 | 1.70 | 2.01 | 1.87 ± 0.09 |
| Luigi | 695 | 1.64 | 1.86 | 1.73 ± 0.11 |

Magikoopa handles about 40% of all innings here. DK makes more plain outs per 9, but the two are level once adjusted. A later section looks at that closely.

### Shortstop

| SS | Nine-inning games | Outs per 9 | Top players | Adjusted outs per 9 |
| --- | --- | --- | --- | --- |
| Yoshi | 8,594 | 4.85 | 4.78 | 4.81 ± 0.04 |
| Birdo | 14,255 | 4.31 | 4.30 | 4.31 ± 0.03 |
| DK | 12,578 | 4.30 | 4.14 | 4.30 ± 0.03 |
| **Benchmark** |  | **4.30** | **4.30** | **4.30** |
| Waluigi | 259 | 4.14 | too few | 4.15 ± 0.21 |
| Dixie | 166 | 4.00 | too few | 3.94 ± 0.32 |
| Petey | 150 | 3.97 | too few | 3.59 ± 0.27 |
| Magikoopa | 416 | 3.87 | too few | 3.97 ± 0.18 |
| Wario | 5,366 | 3.86 | 3.78 | 3.88 ± 0.06 |
| Mario | 626 | 3.75 | 3.86 | 3.70 ± 0.14 |
| Diddy | 293 | 3.73 | too few | 3.70 ± 0.27 |

Yoshi is half an out better than anyone. Birdo and DK are equal, and the other regulars are a clear step down.

### Second base

| 2B | Nine-inning games | Outs per 9 | Top players | Adjusted outs per 9 |
| --- | --- | --- | --- | --- |
| Yoshi | 5,998 | 5.25 | 5.15 | 5.27 ± 0.06 |
| DK | 8,186 | 4.31 | 4.01 | 4.31 ± 0.03 |
| Magikoopa | 737 | 4.26 | 4.60 | 4.25 ± 0.15 |
| Birdo | 8,064 | 4.25 | 3.96 | 4.28 ± 0.04 |
| Waluigi | 616 | 4.18 | 4.10 | 4.18 ± 0.17 |
| Wario | 10,080 | 4.13 | 3.99 | 4.15 ± 0.03 |
| **Benchmark** |  | **4.13** | **3.99** | **4.15** |
| Peach | 710 | 4.11 | 3.95 | 4.05 ± 0.14 |
| Bowser | 1,864 | 4.03 | 3.91 | 3.95 ± 0.09 |
| Diddy | 215 | 4.01 | too few | 3.87 ± 0.24 |
| Daisy | 1,530 | 4.01 | 3.85 | 3.95 ± 0.11 |

This is Yoshi's best spot, worth more than an extra out a game.

### First base

| 1B | Nine-inning games | Outs per 9 | Top players | Adjusted outs per 9 |
| --- | --- | --- | --- | --- |
| Magikoopa | 1,711 | 1.59 | 2.05 | 1.60 ± 0.06 |
| DK | 935 | 1.36 | 1.53 | 1.36 ± 0.09 |
| Waluigi | 7,630 | 1.31 | 1.40 | 1.32 ± 0.02 |
| Birdo | 187 | 1.25 | too few | 1.26 ± 0.20 |
| King Boo | 9,755 | 1.19 | 1.32 | 1.18 ± 0.02 |
| Peach | 581 | 1.13 | 1.28 | 1.09 ± 0.07 |
| Pianta (Blue) | 159 | 1.10 | too few | 1.19 ± 0.16 |
| Boo | 2,787 | 1.10 | 1.19 | 1.06 ± 0.04 |
| Bowser | 6,129 | 1.09 | 1.12 | 1.09 ± 0.03 |
| **Benchmark** |  | **1.09** | **1.19** | **1.09** |
| Wario | 1,291 | 1.07 | 1.15 | 1.10 ± 0.06 |

Magikoopa is the best first baseman by a wide margin, but rarely plays there because third base usually comes first.

### Left field

| LF | Nine-inning games | Outs per 9 | Top players | Adjusted outs per 9 |
| --- | --- | --- | --- | --- |
| Yoshi | 8,151 | 3.50 | 3.39 | 3.51 ± 0.04 |
| Birdo | 826 | 3.30 | 2.81 | 3.16 ± 0.13 |
| Noki (Blue) | 325 | 2.98 | too few | 2.95 ± 0.19 |
| Diddy | 1,363 | 2.98 | 2.82 | 2.91 ± 0.10 |
| Toadette | 1,296 | 2.96 | 3.02 | 2.93 ± 0.08 |
| Mario | 3,872 | 2.90 | 2.98 | 2.89 ± 0.06 |
| DK | 347 | 2.86 | 2.85 | 2.84 ± 0.20 |
| Paratroopa (Red) | 288 | 2.86 | too few | 2.75 ± 0.25 |
| Dixie | 871 | 2.78 | 2.79 | 2.76 ± 0.11 |
| Waluigi | 363 | 2.78 | 2.36 | 2.78 ± 0.18 |
| **Benchmark** |  | **2.76** | **2.67** | **2.80** |

Yoshi leads again. Green Noki, the most common choice, sets the benchmark and just misses the top ten.

### Center field

| CF | Nine-inning games | Outs per 9 | Top players | Adjusted outs per 9 |
| --- | --- | --- | --- | --- |
| Yoshi | 1,179 | 2.18 | too few | 2.11 ± 0.09 |
| Birdo | 288 | 1.87 | too few | 1.88 ± 0.17 |
| DK | 507 | 1.71 | 1.75 | 1.67 ± 0.10 |
| Diddy | 2,038 | 1.65 | 1.44 | 1.58 ± 0.07 |
| Mario | 741 | 1.62 | too few | 1.58 ± 0.10 |
| Noki (Blue) | 271 | 1.58 | too few | 1.57 ± 0.15 |
| Toadette | 579 | 1.57 | too few | 1.60 ± 0.10 |
| Waluigi | 329 | 1.57 | 1.69 | 1.59 ± 0.14 |
| Noki (Green) | 2,319 | 1.53 | 1.48 | 1.48 ± 0.05 |
| Daisy | 528 | 1.51 | 1.37 | 1.43 ± 0.11 |
| **Benchmark** |  | **1.38** | **1.27** | **1.38** |

Yoshi leads by a wide margin, but is rarely used here because teams want him at the other spots.

### Right field

| RF | Nine-inning games | Outs per 9 | Top players | Adjusted outs per 9 |
| --- | --- | --- | --- | --- |
| Yoshi | 365 | 3.58 | 4.17 | 3.64 ± 0.20 |
| Birdo | 150 | 2.98 | too few | 3.13 ± 0.33 |
| Toadette | 3,229 | 2.95 | 3.13 | 2.99 ± 0.06 |
| Luigi | 14,607 | 2.89 | 2.97 | 2.84 ± 0.03 |
| DK | 272 | 2.89 | too few | 2.99 ± 0.21 |
| Noki (Green) | 1,466 | 2.87 | 2.95 | 2.79 ± 0.10 |
| Mario | 17,134 | 2.82 | 2.89 | 2.81 ± 0.03 |
| **Benchmark** |  | **2.82** | **2.89** | **2.81** |
| Paratroopa (Green) | 582 | 2.78 | 2.86 | 2.84 ± 0.16 |
| Noki (Blue) | 183 | 2.77 | too few | 2.98 ± 0.26 |
| Diddy | 756 | 2.77 | too few | 2.87 ± 0.13 |

Yoshi makes the most outs here too, but almost nobody uses Yoshi in right. Among the regulars, only Toadette is clearly better than Mario and Luigi.

## DK or Magikoopa at third?

On plain outs per 9, DK leads in Superstars Off, 2.30 to 2.20. After adjusting, the two are level.

| Third base | DK's nine-inning games | DK minus Magikoopa, adjusted outs per 9 |
| --- | --- | --- |
| Superstars Off, all players | 982 | 0.00 ± 0.12 |
| Superstars Off, under 1500 | 453 | +0.05 ± 0.13 |
| Superstars Off, top players | 359 | −0.05 ± 0.18 |
| Superstars On | 206 | −0.03 ± 0.19 |
| Big Balla | 108 | +0.27 ± 0.26 |
| All three modes together | 1,296 | +0.02 ± 0.10 |

DK has played third for only 2% of innings in Superstars Off, so his margin is wide. Looking only at the 48 players who have used both there for at least five games each, DK came out ahead for 28 of them.

We also checked a different way, by counting how many balls hit toward third became outs for anyone. Teams with DK at third turned slightly fewer into outs than teams with Magikoopa there, by 1.7 ± 1.5 points. King Boo was much worse, by 6.1 ± 0.5 points. Among top players, DK and Magikoopa were even.

**DK is a real alternative to Magikoopa at third, but we can't show he is better.** He is ahead in Big Balla, but that is only 108 games and the margin is nearly as big as the lead.

If you have both, DK at third with Magikoopa at first is the better way around: about 0.2 more outs per 9 than the reverse, because Magikoopa gains more at first than DK does. The catch is that DK is also a good shortstop. If you don't have Yoshi or Birdo, moving DK off short means a drop of about 0.4 outs per 9 to Wario, which costs more than you gain.

## Superstars On and Big Balla

These modes have far fewer games: 6,700 nine-inning games in Superstars On and 4,600 in Big Balla, against 49,600 in Superstars Off. A character can look great or terrible at a spot because of a handful of games, so each table shows the best three among the regulars, meaning characters who play at least 5% of the innings there.

A character who plays there less is included only with at least 100 nine-inning games and a clear lead over the benchmark, both in that mode and in Superstars Off. That keeps good but less common picks like Magikoopa at first, and leaves out characters like Diddy in right field. The top players number needs 50 games.

### Superstars On

<!-- color: 4 5 -->

| Position | Character | Nine-inning games | Outs per 9 vs benchmark | Top players |
| --- | --- | --- | --- | --- |
| 3B | Magikoopa | 2,245 | +0.13 ± 0.05 | 0.00 ± 0.06 |
|  | Waluigi | 529 | 0.00 ± 0.10 | −0.21 ± 0.12 |
|  | Bowser | 339 | 0.00 ± 0.11 | −0.30 ± 0.20 |
| SS | Yoshi | 668 | +0.08 ± 0.12 | +0.22 ± 0.20 |
|  | DK | 1,300 | +0.02 ± 0.08 | 0.00 ± 0.17 |
|  | Birdo | 1,419 | 0.00 ± 0.08 | +0.03 ± 0.15 |
| 2B | Yoshi | 721 | +0.80 ± 0.14 | +0.79 ± 0.27 |
|  | DK | 596 | +0.40 ± 0.14 | +0.21 ± 0.21 |
|  | Birdo | 1,064 | +0.21 ± 0.12 | 0.00 ± 0.20 |
| 1B | DK | 134 | +0.45 ± 0.23 | too few |
|  | Magikoopa | 232 | +0.37 ± 0.16 | +0.51 ± 0.28 |
|  | Waluigi | 524 | +0.20 ± 0.09 | +0.20 ± 0.13 |
| LF | Yoshi | 748 | +0.58 ± 0.13 | +0.54 ± 0.47 |
|  | Toadette | 464 | +0.50 ± 0.20 | +0.74 ± 0.25 |
|  | Mario | 595 | +0.08 ± 0.16 | +0.21 ± 0.22 |
| CF | Yoshi | 824 | +0.66 ± 0.12 | +0.72 ± 0.19 |
|  | Noki (Green) | 477 | +0.10 ± 0.16 | +0.15 ± 0.21 |
|  | Diddy | 471 | +0.08 ± 0.11 | too few |
| RF | Toadette | 932 | +0.19 ± 0.13 | +0.18 ± 0.17 |
|  | Bowser Jr. | 408 | +0.14 ± 0.17 | +0.24 ± 0.31 |
|  | Mario | 1,561 | 0.00 ± 0.09 | −0.05 ± 0.13 |

### Big Balla

<!-- color: 4 5 -->

| Position | Character | Nine-inning games | Outs per 9 vs benchmark | Top players |
| --- | --- | --- | --- | --- |
| 3B | DK | 108 | +0.58 ± 0.25 | +0.54 ± 0.32 |
|  | Magikoopa | 1,195 | +0.31 ± 0.06 | +0.20 ± 0.08 |
|  | Bowser | 230 | +0.19 ± 0.12 | 0.00 ± 0.20 |
| SS | Yoshi | 565 | +0.08 ± 0.16 | +0.42 ± 0.23 |
|  | Birdo | 889 | +0.01 ± 0.11 | +0.16 ± 0.16 |
|  | DK | 904 | 0.00 ± 0.12 | 0.00 ± 0.18 |
| 2B | Yoshi | 325 | +0.87 ± 0.23 | +0.88 ± 0.29 |
|  | DK | 315 | +0.36 ± 0.20 | 0.00 ± 0.34 |
|  | Birdo | 523 | +0.33 ± 0.16 | +0.07 ± 0.22 |
| 1B | Magikoopa | 101 | +0.28 ± 0.21 | too few |
|  | Bowser | 455 | +0.11 ± 0.08 | +0.20 ± 0.16 |
|  | Waluigi | 294 | +0.10 ± 0.12 | +0.03 ± 0.19 |
| LF | Toadette | 356 | +0.44 ± 0.28 | +0.61 ± 0.33 |
|  | Yoshi | 335 | +0.35 ± 0.23 | too few |
|  | Baby Mario | 296 | +0.07 ± 0.23 | +0.07 ± 0.34 |
| CF | Yoshi | 395 | +0.82 ± 0.17 | +0.93 ± 0.26 |
|  | Noki (Blue) | 150 | +0.32 ± 0.29 | +0.49 ± 0.47 |
|  | Dixie | 237 | +0.08 ± 0.18 | +0.51 ± 0.37 |
| RF | Toadette | 831 | +0.48 ± 0.12 | +0.29 ± 0.19 |
|  | Luigi | 826 | +0.16 ± 0.14 | 0.00 ± 0.18 |
|  | Baby Luigi | 268 | 0.00 ± 0.20 | +0.14 ± 0.52 |

- **Yoshi at second and in center holds up in every mode,** with at least 325 games behind it each time. So does Toadette in right field.
- **Magikoopa is above the benchmark at third in every mode.** Top players use Magikoopa there so often that Magikoopa is their benchmark in Superstars On, which is why that number is zero.
- **Many of the other gaps are ties.** The second and third names at a spot are often within the margin of the benchmark.

The DK and Magikoopa numbers at first, and DK at third in Big Balla, rest on few games. Both are well above the benchmark at first in Superstars Off too, where there are far more games.

Superstar hitters send more balls to the outfield. The typical left and center fielder make about one more out per 9 in those modes, and infielders make fewer.

## Skill level in Superstars Off

| Position | Under 1500 | Top players |
| --- | --- | --- |
| 3B | DK +0.18; Magikoopa +0.13; Waluigi 0.00 | Magikoopa 0.00; King Boo −0.13; Waluigi −0.20 |
| SS | Yoshi +0.57; DK +0.10; Birdo 0.00 | Yoshi +0.42; Birdo 0.00; DK −0.13 |
| 2B | Yoshi +1.14; DK +0.29; Birdo +0.14 | Yoshi +1.15; Birdo +0.05; DK 0.00 |
| 1B | Magikoopa +0.38; DK +0.26; Waluigi +0.17 | Magikoopa +0.84; Waluigi +0.29; King Boo +0.17 |
| LF | Yoshi +0.65; Birdo +0.26; Noki (Green) 0.00 | Yoshi +0.77; Toadette +0.24; Mario +0.23 |
| CF | Yoshi +0.80; DK +0.24; Toadette +0.21 | Dixie +0.22; Noki (Green) +0.19; Wario +0.15 |
| RF | Toadette +0.13; Mario +0.01; Luigi 0.00 | Toadette +0.23; Luigi +0.06; Mario 0.00 |

The best three at each spot, with adjusted outs per 9 vs the benchmark. Characters who play less than 5% of the innings at a spot are included only with at least 250 nine-inning games and a clear lead over the benchmark.

- **The best fielder is nearly always the same.** Yoshi leads short, second and left at both levels, and Magikoopa leads first.
- **DK in the middle infield is less special at the top.** He is above typical for players under 1500, but at or a little below typical for top players.
- **Magikoopa is the standard at third for top players.** They use Magikoopa so often that Magikoopa is the typical character there, which is why the number is zero.
- **Magikoopa at first is even better for top players,** +0.84 ± 0.15 compared with +0.38 ± 0.08.

## The WILF Files: what is wrong with Wario in left field?

Wario makes 2.50 outs per 9 in left, among the lowest of the regulars and about 0.3 below typical. He has a slide and good dives, so that looked wrong.

- **He fields fine.** On balls that land in left field, teams with Wario there get outs about as often as expected, +0.4 ± 0.6 points.
- **He gets fewer deep balls.** Only 8.1% of the balls hit against his teams land deep in left, compared with 8.6% to 10.5% for the other regular left fielders.
- **The draft explains a good part of it.** King Boo, Hammer Bro, DK, Wario and Blue Magikoopa hit the most balls deep to left. No character can be picked twice, so if you have Wario, the other team doesn't. DK is often on his team too. Those five account for 16% of the balls hit against Wario's teams, and 22% to 25% against other left fielders.

Low outs per 9 in the outfield can simply mean fewer chances. It is a good stat for the infield and a rougher one for the outfield.

## Limits

- Only the first fielder gets credit, so the player who turns the double play gets nothing.
- An out one fielder takes is sometimes an out a teammate would have made. That is why we checked third base with all outs on that side as well.
- Outs per 9 ignores throws, bobbles and extra bases.

## Biggest takeaways

- **Yoshi leads at shortstop, second base and all three outfield spots in Superstars Off.** The biggest gap is at second, more than a full out per 9 above the benchmark.
- **DK and Magikoopa are level at third base.** DK makes more plain outs per 9, 2.30 to 2.20, but the gap disappears after adjusting for who plays them.
- **Magikoopa is the best first baseman,** 0.5 outs per 9 above the benchmark, and rarely plays there.
- **Toadette is the best of the regular right fielders in all three modes.**
- **Wario's low number in left field is about chances, not fielding.** Balls hit to left become outs about as often as expected with Wario there.
