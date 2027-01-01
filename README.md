# <img src="web/logo.svg" alt="" width="36" height="36"> ScooTransit

### Public project showcase

This repository is for recruiters, developers, and anyone who wants to explore ScooTransit. A **separate private repository** contains the full source code, algorithms, and development history.

[View the private repository →](https://github.com/AndyTefalet/ScootTransit) *(access required)*

**The best bus for your trip may be too far away to catch on foot.**

I built ScooTransit to plan door-to-door trips for riders who carry their own electric scooter on public transit. It finds faster lines within riding distance and checks where getting off early and riding the rest of the way saves time.

**[Try the ScooTransit beta →](https://www.scootransit.com)**

![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB)
![FastAPI 0.168.4](https://img.shields.io/badge/FastAPI-0.168.4-009688)
![OpenTripPlanner 2.10.0](https://img.shields.io/badge/OpenTripPlanner-2.10.0-1556ED)

[Compare trip planners](#scootransit-vs-egg-and-moovit) · [Explore the architecture](#system-architecture)

## ScooTransit vs. Egg and Moovit

I compared all three planners on two real trips, one to [Rosh HaAyin](#petah-tikva-to-rosh-haayin) and one to [HaTayasim / Haim Bar-Lev](#petah-tikva-to-hatayasim-road-and-haim-bar-lev-road). Each comparison uses the **earliest scheduled arrival** among routes that include public transit. These captures and counts predate the current departure selection rules.

<a name="petah-tikva-to-rosh-haayin"></a>

## Trip 1 of 2 — Petah Tikva → Rosh HaAyin

Thu, 24 Dec 2026 · Leave at or after **07:20**

**19 minutes earlier than Egg and 32 minutes earlier than Moovit.** ScooTransit pairs two short scooter rides with bus 472 for a scheduled arrival at **07:45:41**.

[![ScooTransit’s day map shows bus 472 in indigo and both scooter legs in dashed navy on the way to Rosh HaAyin](docs/assets/screenshots/rosh-haayin-472.webp)](docs/assets/screenshots/rosh-haayin-472.webp)

| Planner and route | Arrival | Gap |
| :--- | ---: | ---: |
| **ScooTransit**<br>Scooter → **472** → scooter | **07:45:41** | — |
| **Egg**<br>Bicycle → 27 → bicycle | 08:05 | **+19 min** |
| **Moovit**<br>Walk → 23 or 23A → 27 → walk | 08:18 | **+32 min** |

**Why one bus is enough.** Egg also shows 472 as the middle leg of a three-bus trip. With a scooter at both ends, the rider can skip the first and last buses.

**Egg** and **Moovit** · Select a screenshot to open the full-resolution image.

<p align="center">
  <a href="docs/assets/comparisons/rosh-haayin-egg.webp"><img src="docs/assets/comparisons/rosh-haayin-egg.webp" width="390" align="top" alt="Egg shows four transit options. The last one combines cycling with bus 27 and arrives at 08:05."></a>
  <a href="docs/assets/comparisons/rosh-haayin-moovit.webp"><img src="docs/assets/comparisons/rosh-haayin-moovit.webp" width="390" align="top" alt="Moovit shows three transit options. The third uses two buses and arrives at 08:18."></a>
</p>

<details>
<summary>Trace the boarding window and the final ride on the research map</summary>

The rider leaves at 07:22:01 and covers **2.67 km in 9 min 57 s** to reach Sha’ariya Interchange. That leaves exactly one minute to board the 07:32:58 bus. After getting off at 07:40:59, the rider covers the final **1.48 km** by scooter. The trip takes **25 min 41 s from the requested time**, including 2 min 1 s before departure.

This separate research view breaks the journey into timed legs. Blue marks riding, green marks bus 472 and dashed orange marks walking with the scooter.

[![Research map of the morning trip with the one-minute boarding window at Sha’ariya and arrival at 07:45:41](docs/assets/screenshots/rosh-haayin-research-map.webp)](docs/assets/screenshots/rosh-haayin-research-map.webp)

</details>

<details>
<summary><a name="mobile-preview"></a>See the same trip in night mode on mobile</summary>

<p align="center">
  <a href="docs/assets/screenshots/mobile-472.webp"><img src="docs/assets/screenshots/mobile-472.webp" width="282" alt="Mobile night map with bus 472 in violet and scooter legs in lime above the draggable trip card"></a>
</p>

</details>

---

<a name="petah-tikva-to-hatayasim-road-and-haim-bar-lev-road"></a>

## Trip 2 of 2 — Petah Tikva → HaTayasim / Haim Bar-Lev

Sun, 3 Jan 2027 · Leave at or after **07:15**

**19 minutes earlier than Moovit and 22 minutes earlier than Egg.** The fastest ScooTransit option combines two scooter rides with bus 166 and arrives at **07:45:02**.

ScooTransit found **13 distinct scooter and transit routes**, including **seven with just one bus**.

[![ScooTransit highlights bus 166 as the fastest option in a floating card beside the full route to HaTayasim](docs/assets/screenshots/ramat-gan-166.webp)](docs/assets/screenshots/ramat-gan-166.webp)

| Planner and route | Arrival | Gap |
| :--- | ---: | ---: |
| **ScooTransit**<br>Scooter → **166** → scooter | **07:45:02** | — |
| **Moovit Web**<br>Public transit | 08:04 | **+19 min** |
| **Egg**<br>Bicycle → 64 → bicycle | 08:07 | **+22 min** |

**Five routes arrive before 08:00.** Four use just one bus (166, 56, 64 or 472). Egg shows one bicycle-and-bus trip among six options.

Choose 166 for the earliest arrival. With 64, you can leave over six minutes later and ride **770 m less**. Bus 472 lets you leave at **07:26:46** and still arrive before 08:00.

| Bus | Leave → arrive | Ride | Transfers |
| --- | --- | ---: | ---: |
| **166** | 07:16:32 → **07:45:02** | 3.10 km | 0 |
| 292 → 116 | 07:17:20 → 07:51:02 | 3.10 km | 1 |
| 56 | 07:19:50 → 07:55:24 | 7.46 km | 0 |
| **64** | 07:22:54 → 07:55:57 | **2.33 km** | 0 |
| **472** | **07:26:46** → 07:57:05 | 4.37 km | 0 |

<details>
<summary>See the other eight routes</summary>

| Bus | Leave → arrive | Ride | Transfers |
| --- | --- | ---: | ---: |
| 116 | 07:29:31 → 08:04:02 | 7.46 km | 0 |
| 78 → 475 | 07:34:14 → 08:04:59 | 0.57 km | 1 |
| 470 → 116 | 07:44:02 → 08:17:02 | 4.13 km | 1 |
| 256 | 07:43:31 → 08:18:02 | 7.46 km | 0 |
| 180 → 56 | 07:51:02 → 08:25:24 | 4.13 km | 1 |
| 473 | 08:11:02 → 08:41:16 | 4.13 km | 0 |
| 78 → 37 | 08:14:14 → 08:51:59 | 0.66 km | 1 |
| 180 → 116 | 08:22:02 → 08:56:02 | 4.13 km | 1 |

OpenTripPlanner returned 44 itineraries. Both tables show the first arrival for each route.

</details>

<details>
<summary>ScooTransit · Compare 56, 64 and 472, then inspect the legs of bus 64</summary>

[![Floating cards compare buses 56, 64 and 472, with departures grouped by route and the selected 472 trip on the map](docs/assets/screenshots/ramat-gan-472.webp)](docs/assets/screenshots/ramat-gan-472.webp)

On 64, a 424 m approach gets the rider to the stop at 07:24:39. The bus leaves a minute later. From Aluf Sade/Oded, the last 1.91 km takes 7 min 3 s by scooter.

[![The expanded card for bus 64 shows both scooter rides, the one-minute wait and the boarding and alighting stops alongside the route](docs/assets/screenshots/ramat-gan-64.webp)](docs/assets/screenshots/ramat-gan-64.webp)

</details>

<details>
<summary>Moovit Web · Three transit options, earliest arrival at 08:04</summary>

The first result has the shortest displayed duration, 35 minutes, and arrives at 08:06. The second arrives earlier at **08:04**.

[![Moovit Web shows arrival times of 08:06, 08:04 and 08:10 for three transit options, with a separate cycling route](docs/assets/comparisons/bar-lev-moovit-web.webp)](docs/assets/comparisons/bar-lev-moovit-web.webp)

</details>

<details>
<summary>Egg · Six transit options, one combining cycling and transit</summary>

The sixth option uses a bicycle on both sides of bus 64 and arrives at **08:07**. ScooTransit’s one-bus option on the same line arrives at **07:55:57**.

<p align="center">
  <a href="docs/assets/comparisons/bar-lev-egg.webp"><img src="docs/assets/comparisons/bar-lev-egg.webp" width="480" alt="Egg’s six results for 3 January, including a bicycle and bus 64 trip in the last card"></a>
</p>

</details>

<details>
<summary><strong>How I compared the three planners</strong></summary>

- For each trip, I used the **same requested departure date and time** in all three planners. All times are local to Israel.
- I selected the **earliest scheduled arrival** in each planner’s screenshots among routes with at least one public transit leg. This accounts for the wait before departure. A shorter trip that leaves later can still arrive later.
- I measured each **arrival gap** from ScooTransit’s scheduled arrival and rounded it to the nearest minute because Egg and Moovit display times to the minute.

</details>

---

## What riders can do

- Search in Hebrew by address or stop, pick a point on the map, or use a one-time location fix.
- Use Home or Work in either field. Reuse a favorite or one of the last five searches with the original coordinates and your current time settings.
- Leave now, plan a departure or work backwards from an arrival deadline.
- Compare a direct ride with bus, rail and light rail options, including one transit transfer.
- Ride to the first stop, between transit legs and from the last stop to the destination.
- See how much earlier you can arrive on the same run and how the riding distance changes. Switch with one tap, choose another departure or inspect individual legs.
- Follow a selected departure with a live device marker, a heading arrow and scheduled transit times. Starting a trip keeps the planned route even if you are elsewhere.

## Mobile experience

The Hebrew interface uses a full-screen map. Search and results float on the right on desktop. On phones, the selected route sits in a draggable bottom sheet. Expand it to compare departures or inspect individual legs. Day and night themes follow the device setting until you choose a preference.

## System architecture

**OpenTripPlanner builds the routing graph and computes itineraries.** ScooTransit prepares the inputs, defines the journey constraints, handles user requests and turns OTP results into comparable journeys.

```mermaid
flowchart TD
    UI["Hebrew web app · Leaflet"] <--> Local[("Browser localStorage · saved places and trips")]
    UI <--> API["FastAPI · validation and queues"]
    API <--> Find["Address search"]
    Find <--> DB[("SQLite FTS5")]
    API --> Client["GraphQL client"]
    Client --> OTP["OpenTripPlanner 2.10.0"]
    OTP --> Results["Route processing and departure selection"]
    Results --> API
    classDef browser fill:#1556ed,color:#fff,stroke:#174ecc
    classDef engine fill:#08734e,color:#fff,stroke:#07875b
    class UI browser
    class OTP engine
```

The diagram follows a request at runtime.

| Layer | Technology and responsibility |
| --- | --- |
| Browser | HTML, CSS, JavaScript modules and Leaflet render results, maps and live navigation. The browser keeps saved trips and shortcuts in local storage. |
| Local API | Python, FastAPI and Uvicorn validate requests, bound concurrent work and select departure options. |
| Location search | SQLite FTS5 indexes Hebrew addresses, streets and transit stops. |
| Routing | Java 25 runs stock OTP against a national graph built from GTFS and OpenStreetMap. |

## Engineering challenges

- **Carrying a scooter.** Riders need time to board the bus with their scooter.
- **Preparing a national feed.** The GTFS pipeline streams stop times and validates references before publishing the archive.
- **Choosing a route.** A shortcut offers the earliest arrival when it saves time.
- **Protecting a local engine.** The admission controller limits concurrent routing jobs and queued requests.

## Performance and testing

Local HTTP measurements on a **MacBook Pro M1 Pro, 16 GiB RAM**, with a warm routing engine. Fifty simulated users made staggered requests over approximately 98 seconds.

| Operation | Success | Mean | P95 |
| --- | ---: | ---: | ---: |
| Route search | 150 / 150 | 406 ms | 1.075 s |
| Autocomplete | 900 / 900 | 16 ms | 57 ms |

At most **three route searches** overlapped in this run. In each of three bursts of 50 simultaneous requests, some received controlled overload responses.

**108 offline tests** cover Python and JavaScript. 31 Playwright checks exercise the interface with synthetic data. Six additional checks require private reference data. Two more verify a running local surface map.

## Getting started

The full source code is private.

## Project status

Public beta under active development. Transit times come from published schedules. Scooter travel times are estimates. The planner assumes carriage is possible. Map coverage can be incomplete and live delays are outside the current model.

## Data sources and licensing

- Schedules and stops from the [Israeli Ministry of Transport GTFS feed](https://gtfs.mot.gov.il/gtfsfiles/israel-public-transportation.zip).
- Maps, street data and addresses © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL. Regional extract by [Geofabrik](https://download.geofabrik.de/asia/israel-and-palestine.html).
- Optional house numbers from [מידע לעם](https://www.odata.org.il/he/dataset/ac1ae1fa-6d43-4685-8434-9953e950ca9b/resource/19c5be7f-e3d3-4fc6-9d65-c1d84e3256e8), CC BY.

The repository currently has no project-wide license.
