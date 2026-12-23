---
title: Same hand or opposite hand?
date: 2026-12-21
characters: Toad, Peach, Birdo, Magikoopa, Mario, Petey, Bowser, Boo
order: 8
modes: Superstars Off, Superstars On, Big Balla
summary: In real baseball, hitters do better against a pitcher who throws with the opposite hand. Mario Superstar Baseball is the reverse. Hitters strike out about 2 points more against the opposite hand in every mode, because they miss more pitches away from them. In Superstars Off their OPS drops too, by .010, or .024 between top players. It depends more on the character. In Superstars Off, Toad, Peach, Birdo, Magikoopa and Mario lose .035 to .076 of OPS against the opposite hand, while Petey and Bowser gain about .050. On the mound, Boo gains the most, with 4 points more strikeouts and .039 less OPS allowed.
---

## The question

Every character can bat and pitch with either hand. Real baseball teams try to give their hitters a pitcher of the opposite hand. We wanted to know whether that holds here, how much it is worth, and which characters it helps or hurts, both hitting and pitching.

## Data and method

We used ranked and tournament games with complete pitch logs from the Project Rio database, March 2023 to December 2026: 1.65 million plate appearances in Superstars Off, 187,000 in Superstars On and 153,000 in Big Balla.

- **Same hand** means a lefty hitter against a lefty pitcher, or righty against righty. **Opposite hand** is the other two. This is the hand actually used in that game, not whether it is the character's default.
- **Walks on purpose** are left out: hit by pitches and walks on four straight balls. Bowser gets those more often from opposite-hand pitchers, 33% of the time against 26%, which would make him look better than he is.
- **Top players:** 38 players with over 100 total games and a win rate of 55% or higher across Superstars Off, Hazards, Superstars On and Big Balla combined, who are known in the community. Their columns only use games between two of them.

All the tables are actual results. In the change columns, green is good for the character and orange is bad, and a change close to zero has no color. All the Toad colors count as one character, and so do the Shy Guys and the Magikoopas. The hitter tables count every pitcher together, and the pitcher tables count every hitter together.

## What happened

| Hitters | Same hand | Top matchups | Opposite hand | Top matchups |
| --- | --- | --- | --- | --- |
| Superstars Off, strikeouts | 11.2% | 10.7% | 12.9% | 12.6% |
| Superstars Off, hits | 38.3% | 39.9% | 37.9% | 38.5% |
| Superstars Off, home runs | 3.4% | 3.8% | 3.3% | 4.1% |
| Superstars Off, OPS | .942 | .976 | .932 | .952 |
| Superstars On, strikeouts | 13.8% | 14.1% | 15.7% | 17.2% |
| Superstars On, hits | 37.6% | 38.4% | 37.9% | 37.5% |
| Superstars On, home runs | 6.4% | 9.2% | 6.7% | 9.5% |
| Superstars On, OPS | 1.036 | 1.114 | 1.051 | 1.101 |
| Big Balla, strikeouts | 13.3% | 13.6% | 14.8% | 16.2% |
| Big Balla, hits | 33.6% | 33.5% | 33.8% | 33.3% |
| Big Balla, home runs | 6.2% | 8.3% | 6.4% | 8.5% |
| Big Balla, OPS | .937 | .983 | .944 | .992 |

Strikeouts go up against the opposite hand in all three modes, by more between top players. Hits, home runs and OPS change much less. OPS drops by .010 in Superstars Off, or .024 in top matchups, and goes up slightly for all players in Superstars On and Big Balla.

We also checked the same hitter against the same pitching character thrown with each hand, such as Yoshi against a lefty Boo and a righty Boo. That gives about the same answer for Superstars Off: 2.2 points more strikeouts, with a margin of error of 0.3.

## Why it happens

| Superstars Off | Same hand | Top matchups | Opposite hand | Top matchups |
| --- | --- | --- | --- | --- |
| Misses per swing | 33.6% | 32.5% | 35.7% | 35.2% |
| Misses that were on pitches away | 38% | 44% | 46% | 53% |
| Sour contact | 21.9% | 15.4% | 18.7% | 13.4% |

Against the opposite hand, more of the misses come on pitches away from the hitter. The trade is that hitters make less sour contact when they do connect. That is why the extra strikeouts cost so little. It evens out less for top players, who don't hit much sour contact to begin with.

## Which hitters gain and lose

This is every hitter's all-time record in Superstars Off, against the same hand and against the opposite hand. The hitter with the biggest gain in OPS comes first.

<!-- color: 6 7 -->

| Hitter, OPS | Same hand | Top matchups | Opposite hand | Top matchups | Change | Top matchups |
| --- | --- | --- | --- | --- | --- | --- |
| Petey | 1.144 | 1.299 | 1.197 | 1.371 | +.053 | +.073 |
| Bowser | 1.502 | 1.687 | 1.554 | 1.737 | +.052 | +.050 |
| Daisy | .771 | .710 | .800 | .759 | +.029 | +.049 |
| Shy Guy | .750 | too few | .769 | too few | +.019 | too few |
| Wario | .805 | .799 | .822 | .800 | +.018 | +.002 |
| Pianta (Red) | .767 | .857 | .778 | .862 | +.011 | +.006 |
| Diddy | .602 | .589 | .610 | .529 | +.008 | −.060 |
| Toadsworth | .967 | .974 | .974 | .973 | +.007 | −.001 |
| DK | 1.063 | 1.115 | 1.069 | 1.125 | +.006 | +.010 |
| Paratroopa (Green) | .812 | .805 | .818 | .771 | +.006 | −.033 |
| Bowser Jr | .741 | .839 | .746 | .793 | +.005 | −.046 |
| Luigi | .821 | .800 | .824 | .793 | +.003 | −.007 |
| Dixie | .664 | .690 | .663 | .631 | −.002 | −.059 |
| Hammer Bro | 1.175 | 1.296 | 1.171 | 1.303 | −.004 | +.007 |
| Waluigi | .746 | .787 | .740 | .761 | −.006 | −.026 |
| Noki (Green) | .865 | .832 | .856 | .825 | −.009 | −.007 |
| Yoshi | .865 | .819 | .852 | .775 | −.013 | −.044 |
| Boomerang Bro | 1.175 | 1.216 | 1.161 | 1.194 | −.013 | −.021 |
| Boo | .871 | .844 | .855 | .825 | −.016 | −.019 |
| Dry Bones (Green) | .921 | .917 | .903 | .880 | −.018 | −.037 |
| King Boo | 1.004 | 1.069 | .985 | 1.077 | −.019 | +.009 |
| Toadette | .592 | .552 | .565 | .514 | −.027 | −.038 |
| Mario | .957 | .949 | .922 | .892 | −.035 | −.057 |
| Magikoopa | .979 | 1.011 | .940 | .965 | −.039 | −.046 |
| Birdo | 1.112 | 1.109 | 1.073 | 1.024 | −.039 | −.085 |
| Peach | .698 | .700 | .656 | .666 | −.042 | −.035 |
| Toad | .888 | .883 | .812 | .766 | −.076 | −.117 |
| Fire Bro | 1.327 | 1.386 | 1.232 | 1.360 | −.096 | −.026 |

- **Toad, Peach, Birdo, Magikoopa and Mario lose the most of the regular picks,** .035 to .076. Between top players Birdo loses .085 and Toad .117.
- **Petey and Bowser are the only two who clearly do better against the opposite hand,** by about .050.
- **Fire Bro has the biggest drop,** but he is picked much less, and it mostly goes away between top players.
- **Small changes can be luck.** For the most common hitters that means anything under about .020, or about .040 between top players. Rarer picks need more.

Strikeouts change more clearly. Here the hitter whose strikeouts drop the most comes first.

<!-- color: 6 7, fewer is better -->

| Hitter, strikeouts | Same hand | Top matchups | Opposite hand | Top matchups | Change, points | Top matchups |
| --- | --- | --- | --- | --- | --- | --- |
| Hammer Bro | 22.0% | 20.9% | 20.0% | 20.0% | −2.0 | −0.9 |
| DK | 17.3% | 14.9% | 15.7% | 13.4% | −1.6 | −1.5 |
| Bowser | 22.1% | 16.1% | 20.6% | 14.5% | −1.5 | −1.6 |
| Fire Bro | 19.7% | 19.0% | 19.5% | 18.3% | −0.2 | −0.7 |
| Boo | 10.8% | 7.5% | 11.1% | 8.9% | +0.3 | +1.3 |
| Waluigi | 5.5% | 4.7% | 5.8% | 5.5% | +0.4 | +0.9 |
| Pianta (Red) | 9.3% | 10.7% | 10.1% | 11.8% | +0.8 | +1.1 |
| Toadsworth | 11.2% | 8.6% | 12.4% | 10.6% | +1.2 | +2.0 |
| Petey | 15.1% | 20.2% | 16.4% | 19.5% | +1.4 | −0.7 |
| Shy Guy | 8.8% | too few | 10.3% | too few | +1.4 | too few |
| Noki (Green) | 6.2% | 7.6% | 7.8% | 8.1% | +1.6 | +0.5 |
| Boomerang Bro | 20.8% | 16.3% | 22.5% | 17.9% | +1.8 | +1.6 |
| Wario | 8.6% | 9.2% | 10.6% | 10.8% | +2.0 | +1.6 |
| Bowser Jr | 9.0% | 10.4% | 11.0% | 14.1% | +2.1 | +3.7 |
| Magikoopa | 5.3% | 5.6% | 7.5% | 8.7% | +2.1 | +3.1 |
| Yoshi | 6.5% | 7.1% | 8.7% | 10.4% | +2.2 | +3.3 |
| Daisy | 9.1% | 8.0% | 11.6% | 11.4% | +2.6 | +3.4 |
| Paratroopa (Green) | 8.7% | 8.1% | 11.3% | 11.8% | +2.6 | +3.7 |
| Luigi | 6.8% | 7.3% | 9.6% | 10.3% | +2.8 | +3.1 |
| Mario | 10.0% | 9.6% | 13.2% | 13.9% | +3.1 | +4.3 |
| Birdo | 8.3% | 9.2% | 11.4% | 14.5% | +3.2 | +5.3 |
| Dry Bones (Green) | 9.0% | 9.8% | 12.8% | 14.8% | +3.8 | +4.9 |
| Peach | 9.7% | 11.2% | 13.7% | 17.6% | +4.0 | +6.5 |
| Diddy | 9.9% | 11.1% | 14.0% | 16.0% | +4.1 | +4.9 |
| King Boo | 18.8% | 16.6% | 23.4% | 21.0% | +4.6 | +4.4 |
| Dixie | 12.5% | 10.7% | 17.3% | 17.1% | +4.7 | +6.4 |
| Toadette | 9.8% | 10.3% | 14.9% | 16.5% | +5.0 | +6.2 |
| Toad | 10.6% | 9.9% | 16.7% | 18.7% | +6.1 | +8.8 |

- **Toad strikes out 6 points more against the opposite hand.** Toadette, Dixie, King Boo, Diddy and Peach go up by 4 to 5.
- **Hammer Bro, DK and Bowser strike out less,** by 1.5 to 2 points.

## Which pitchers gain and lose

This is every pitcher's all-time record in Superstars Off. For a pitcher, less OPS is better, so the pitcher whose OPS allowed drops the most against the opposite hand comes first.

<!-- color: 6 7, fewer is better -->

| Pitcher, OPS allowed | Same hand | Top matchups | Opposite hand | Top matchups | Change | Top matchups |
| --- | --- | --- | --- | --- | --- | --- |
| Boo | .936 | .961 | .897 | .919 | −.039 | −.042 |
| Waluigi | .959 | 1.006 | .928 | .975 | −.031 | −.032 |
| Shy Guy | .918 | too few | .889 | too few | −.029 | too few |
| Peach | .913 | .978 | .892 | .938 | −.021 | −.039 |
| Dry Bones (Green) | 1.007 | .955 | .997 | 1.009 | −.010 | +.054 |
| Dixie | .907 | .960 | .911 | .943 | +.004 | −.017 |
| Diddy | .940 | .976 | .947 | .964 | +.007 | −.013 |
| King Boo | .992 | 1.030 | 1.005 | .977 | +.013 | −.053 |
| Daisy | .994 | 1.027 | 1.008 | .976 | +.014 | −.051 |
| Toadsworth | 1.043 | 1.047 | 1.059 | 1.054 | +.015 | +.008 |
| Noki (Green) | .988 | 1.006 | 1.010 | 1.020 | +.022 | +.015 |

- **Boo, Waluigi and Peach do better against the opposite hand,** by .021 to .039.
- **Dixie and Diddy are about even.** The rest pitch much less, and their changes are small enough to be luck.

Here are the strikeouts, with the biggest gain first.

<!-- color: 6 7 -->

| Pitcher, strikeouts | Same hand | Top matchups | Opposite hand | Top matchups | Change, points | Top matchups |
| --- | --- | --- | --- | --- | --- | --- |
| Boo | 11.2% | 11.5% | 15.2% | 15.9% | +4.0 | +4.4 |
| Dixie | 11.5% | 10.1% | 13.3% | 12.2% | +1.8 | +2.1 |
| Noki (Green) | 7.5% | 7.3% | 9.0% | 9.0% | +1.6 | +1.6 |
| Daisy | 9.0% | 5.9% | 10.2% | 8.6% | +1.2 | +2.8 |
| Shy Guy | 10.7% | too few | 11.9% | too few | +1.1 | too few |
| King Boo | 7.5% | 7.3% | 8.6% | 9.3% | +1.1 | +2.0 |
| Waluigi | 11.6% | 10.5% | 12.4% | 10.6% | +0.8 | +0.1 |
| Peach | 12.0% | 10.8% | 12.6% | 12.6% | +0.6 | +1.8 |
| Diddy | 13.3% | 13.8% | 13.2% | 13.0% | −0.1 | −0.8 |
| Toadsworth | 7.9% | 7.4% | 7.8% | 7.4% | −0.1 | 0.0 |
| Dry Bones (Green) | 7.2% | 7.4% | 6.3% | 5.7% | −0.9 | −1.7 |

- **Boo gains 4 points of strikeouts,** more than twice as many as any other pitcher.
- **Dixie gains almost 2,** and Diddy doesn't gain any.

## Skill level

| Superstars Off | OPS, same hand | OPS, opposite hand | Strikeouts, same hand | Strikeouts, opposite hand |
| --- | --- | --- | --- | --- |
| Both players under 1500 | .897 | .904 | 12.3% | 13.8% |
| Top hitter against anyone else | 1.137 | 1.111 | 8.3% | 9.2% |
| Anyone else against a top pitcher | .784 | .769 | 13.5% | 16.4% |
| Both top players | .976 | .952 | 10.7% | 12.6% |

**Top pitchers get the most extra strikeouts,** about 3 points against anyone who isn't a top player. Below 1500, hitters don't lose any OPS against the opposite hand.

## Limits

- These are totals, so they include who was on the other side. Boo and Waluigi mostly throw lefty, and Dixie, Diddy and Peach mostly throw righty. Bowser and Petey almost always bat lefty, so lefty pitchers nearly always face them as the same hand.
- Players choose which hand to use, so someone who throws a character with the less common hand may not pitch like everyone else.
- Superstars On and Big Balla have too few games to split by character.

## Biggest takeaways

- **It's the reverse of real baseball.** Hitters strike out more against the opposite hand in every mode, and in Superstars Off their OPS drops too.
- **Hitters strike out about 2 points more against the opposite hand in every mode.** Between top players in Superstars On and Big Balla it's about 3.
- **Toad, Peach, Birdo, Magikoopa and Mario lose the most OPS of the regular picks,** .035 to .076. Petey and Bowser gain about .050.
- **Toad strikes out 6 points more against the opposite hand.** Hammer Bro, DK and Bowser strike out less.
- **Boo gains the most as a pitcher,** with 4 points more strikeouts and .039 less OPS allowed.
