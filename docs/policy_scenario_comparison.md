# Lotline: Policy Scenario Comparison

<!-- Rules §7a(6): max 4 pages, single-spaced, non-technical. The four-page letter layout is built from this text. -->

Ben Cappellacci · November 27, 2026 · Housing Data and Technology Innovation Challenge

Across America states and cities are short of homes and for many homes are getting harder to afford. Lawmakers want to act and have a number of field-tested policies at their disposal, including letting homeowners add a backyard cottage or basement apartment (an ADU), let builders put duplexes, triplexes and other small buildings on lots zoned for one house, and cutting the fees cities charge on new homes.

Gathering political will to enact housing reform is difficult and with so many policy ideas available, what's important to know is how effective these policies will actually be. We built an analytical tool called Lotline to understand how much new housing states can expect from these rules. We studied six very different states (Minnesota, North Carolina, Ohio, Oregon, Texas and Wisconsin) and more than 4,000 cities, towns and counties within them. We built a model that learns from places that have already made these changes, and use it to estimate how much housing each reform would add over the five years from 2027 to 2031, compared with the status quo.

Here is what we think lawmakers should take from what we learned:

- **Legalizing small multi-unit buildings has the most upside.** It has the highest potential new housing of the three reforms in every state we studied. Where cities have tried it, builders showed up.
- **Zoning reform is free but fee cuts are not.** Allowing ADUs and small buildings costs a state nothing. A fee cut gives up roughly $2 million or more in fees for every home it adds.
- **Missing Middle and ADUs are more affordable alternatives.** In all six states we studied, a unit in a small building is within reach of a lower income than a new house.
- **ADUs are the safe, modest bet.** They add the fewest homes with the most certainty, and are most effective in cities where they aren't legal yet.
- **These policies are not a magic solution for housing shortfalls.** The best result we saw in any state covers under 6% of that state's shortage. These are low-cost first steps, not the whole answer.

The rest of this paper shows what we predict these policies could do versus the benchmark and the main takeaways of our research.

## Comparing to the benchmark: three reforms across six states

We compared each reform to a baseline where nothing changes, meaning every city keeps its current rules and any laws already passed and the economy stays about where it is today. The second figure below shows how many net new homes each reform would add on top of that baseline over five years based on our model. Each number is the midpoint of 1,000 runs of the model, where each run took into account different variables in the housing market and each bar holds the middle 80% of those runs.

The Challenge asks every team to assume development fees of $50,000 per home but real fees we researched are far lower than that. For example, the median Minnesota city we looked at charges about $9,200, and cutting real fees in half adds only a fraction of what the scenario fees would reduce.

When we say net new homes we leave out permits that never get finished, permits that only legalize a unit that already exists and homes that would have been built somewhere else in the state anyway. The reforms shouldn't be added together because ADUs and Missing Middle compete for the same lots and we modeled each reform on its own.

**At a glance: Minnesota, 2027–2031**

![Minnesota at a glance: about 183,000 homes needed over five years, about 92,000 expected with no change, a gap of about 91,000, and the net new homes each reform adds as a share of that gap](img/psc-at-a-glance.svg)

*Source: Lotline release app-2026-11-27. Housing needs adds today's shortage, expected household growth and homes lost. Ranges in our prediction are the middle 80% of Lotline model runs.*

**Net new homes each reform would add over five years (2027–2031), compared with the baseline.** Each bar holds the middle 80% of model runs, and the mark and number show the midpoint. The scale multiplies by ten at each gridline.

![Net new homes over five years by state and reform on a log scale, showing the midpoint and the middle 80 percent of model runs](img/psc-figure-1-net-new-homes.svg)

*Source: Lotline release app-2026-11-27. Net new homes over 2027–2031 from 1,000 model runs per state and reform.*

## Legalizing small multi-unit buildings has the most upside

When we look across different states multiplex units have the highest potential to adding new housing. In St. Paul, Minnesota before reform, the city permitted about 6 new buildings of 2 to 4 homes a year. In the first full year after the reform it permitted 33, and 55 over the first two years. We had locked in a prediction of 9 to 28 before we looked at the real numbers, so the reform worked faster than our model expected.

When we apply what we learned to whole states, Missing Middle is the reform with the most potential new housing:

- **Minnesota** would more than double the small multi-unit buildings it permits. In the top one in ten runs of our model the reform adds permits equal to a fifth of everything the state builds today.
- **North Carolina** would nearly double its small multi-unit permits.
- **Texas** would see the largest numbers, with about 8,400 net new homes at the midpoint and more than 53,000 in the top one in ten runs.

Missing Middle has the highest potential of the three reforms in all six states, but it is also the hardest to predict.

## Zoning reform is free but fee cuts are not

Allowing ADUs and Missing Middle doesn't cost a state any public money. A fee cut does, because cities give up the fees on every new home including the ones that would have been built anyway.

Using the Challenge's numbers, Minnesota's cities would give up $25,000 on each of about 65,000 homes in buildings of one to four units. That adds up to roughly $1.6 billion in exchange for about 620 additional permits. When we ran the same math for all six states, the fees given up came to between $1.8 million and $3.6 million for each permit added.

A fee cut also doesn't make anything newly legal to build. It makes homes that are already allowed a little cheaper, and in every state we studied it increases building by less than 1%.

## Missing Middle and ADUs are more affordable alternatives

The number of homes is only part of the story because who can afford them matters too. In all six states we studied, a home in a small multi-unit building is within reach of a household with a lower income than a new single-family house requires.

**In Minnesota an ADU or a duplex unit is within reach of a lower income than a new house.** Household income each new home needs, as a share of area median income.

![Income needed in Minnesota for an ADU, a unit in a duplex to fourplex and a new single-family house, as a share of area median income](img/psc-figure-2-affordability.svg)

*Source: Lotline release app-2026-11-27, Minnesota statewide; HUD 2026 area median income.*

*A note on the bands in the chart: a new home priced for households earning under 60% of the area median income usually can't be built without public subsidy, while above 80% zoning reform alone can deliver it.*

The difference is biggest where houses are most expensive. In Oregon a new house takes about twice the income that a unit in a duplex does. In Minnesota a household earning 60% of the area median income can't afford the new house but can rent the duplex unit for about $1,580 a month.

It's worth noting that these are the rents our model assumes and not rents it predicts, and new homes often rent for more than the local median.

## ADUs are the safe, modest bet

ADUs have the narrowest range of the three reforms because homeowners build them one at a time and at a steady pace. How much the reform adds depends on how much a state already allows:

- **Ohio** would more than triple the ADUs it permits.
- **Texas and Minnesota** would more than double theirs.
- **Oregon** would see almost no change because state law has required most cities to allow ADUs since 2018.

Oregon's result being close to zero doesn't mean the reform failed there. It means the reform is already working.

## These policies are not a magic solution for housing shortfalls

We also want to be upfront about the results that complicate the picture:

- **No single reform closes a housing shortage.** The best midpoint result we saw in any state covers under 6% of that state's estimated shortage. In Minnesota, Missing Middle covers about 1.4% of the gap between what the state needs and what it is on track to build.
- **Oregon's statewide Missing Middle reform has been slow.** After the state legalized small multi-unit buildings, building came in at the very bottom of the range our model predicted. St. Paul shows that reform can work quickly and Oregon shows that it doesn't always.

## The drivers of differences between states

A shortage of eligible land isn't what holds these reforms back. In Minnesota a Missing Middle building would make financial sense on roughly 370,000 lots, but in places that already allow these homes only a small fraction of one percent of land owners build one in any given year.

Three things explain most of the differences between the reforms and between the states:

- **Who does the building.** Builders add two to four homes at a time and tend to build in bursts, while homeowners add one ADU at a time.
- **What the law already allows.** Each result only counts what a reform adds beyond current rules, which is why Oregon's ADU number is close to zero. Oregon has required most of its cities to allow ADUs since 2018 so there is little left for the reform to add.
- **How big the housing market is.** Texas builds about a million homes every five years so every reform adds the most homes there.

## Which assumptions matter most

Every result the model produces is a range. For each reform we measured how much of that range is explained by each thing the model is unsure about, and in Minnesota one assumption about how people respond does most of the work:

| Reform | High end ÷ low end of its range | The assumption it hinges on | Share of the range explained |
|---|---|---|---|
| Missing Middle | ~43× | How readily landowners and builders use the new rules | 93% |
| Fee cut | ~14× | How strongly building responds to lower fees | 93% |
| ADUs | ~4× | How fast owners add ADUs, and how much today's partial local rules already count | ~72% |

The other five states look much the same for Missing Middle and fees. For a state that passes Missing Middle reforms this means the first two years of permit counts will tell lawmakers more than any model can. For ADUs, more of the range comes from differences between places and their local rules. Things like construction costs, how many permits get completed and building that shifts between cities each explain less than 10%.

## How we tested the model

Any model can be made to fit the past, so we wanted a harder test. We made Lotline's predictions for places and years it had never seen and then compared them with the real permit counts. Below are some of the results including the ones we got wrong.

| Blind test | Predicted range | What happened | Result |
|---|---|---|---|
| Charlotte, 2–4 unit buildings after reform, 2023–2025 | 89 to 172 | 119 | Inside |
| Oregon statewide, 2–4 unit buildings after reform, 2018–2025 | 1,738 to 6,469 | 1,753 | Inside, at the low edge |
| St. Paul, 2–4 unit buildings after reform, 2024–2025 | 9 to 28 | 55 | Missed low |
| Portland, ADUs, 2018–2025 | 3 to 1,418 | 1,930 | Missed low |

Here is what we took from the tests:

- **The model points in the right direction.** In St. Paul it did better in both years than a forecast that assumed no reform, but it underestimated how fast the reform worked.
- **When the model misses it usually misses low.** Across the six tests we ran, two landed inside the range and four came in above it, which suggests our numbers are more likely cautious than generous. We refit the model after scoring the St. Paul test.

## Limitations: what the tool cannot tell you

Lotline is built to answer one question across several scenarios: how much new housing a state can expect from a reform? We performed rigorous data analysis, modeling and stress testing but it's important to know the limitations of the model. There are a number of things it can't tell you:

- **What will happen on one lot or in one small town.** The results hold for states and their regions.
- **What homes will cost or who will live in them.** Lotline estimates how many homes get built, and the affordability figures above are context based on assumed rents.
- **What happens if a state passes all three reforms together.** We modeled each one separately and the totals can't be added up.
- **The full effect of Missing Middle.** National permit data groups buildings of 5 and 6 homes with large apartments, so we only count buildings of 2 to 4 homes and our result is a floor.
- **How the details of a law change the outcome.** We assume clean statewide rules, and things like owner-occupancy requirements, design review or slow permitting can reduce what gets built.
- **What happens in a different economy or after year five.** The baseline assumes conditions like today's and we use the same national construction costs everywhere.

## How we ran the numbers

Lotline generates statewide estimates and not forecasts for any one city. We modeled six states over 2027 to 2031, with Minnesota as our benchmark state and Wisconsin used only to test our data ingestion for additional states. The reforms follow the Challenge Handbook's definitions and all figures come from release `app-2026-11-27`, which is what the [live tool](https://cappellacci.github.io/lotline/) shows. Our full method is in the [Model & Assumptions Overview](model_and_assumptions.md).
