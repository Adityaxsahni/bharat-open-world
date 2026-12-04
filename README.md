# Bharat Open World

[![CI](https://github.com/Adityaxsahni/bharat-open-world/actions/workflows/ci.yml/badge.svg)](https://github.com/Adityaxsahni/bharat-open-world/actions/workflows/ci.yml)

An open-world game set on India's Konkan coast, running in the browser. Two cities, a container port, airports, a coastal railway with a bullet train, ferries, buses, traffic with police and signals, the sea, the mountains, and thirty residents who live out a full day: they sleep, jog, drink chai, go to work, chat, dance at the evening garba and take trips to the other city.

Everything you see was modelled in Blender and runs in real time with [three.js](https://threejs.org/).

![Morning chai at a street stall](docs/screenshots/chai-stall-morning.jpg)

## Play

- **Online:** https://adityaxsahni.github.io/bharat-open-world/ (GitHub Pages, once enabled for this repository)
- **Locally:** the game loads its 3D models over HTTP, so it needs a small web server rather than opening the file directly:

  ```bash
  git clone https://github.com/Adityaxsahni/bharat-open-world.git
  cd bharat-open-world
  python -m http.server 8000
  ```

  Then open http://localhost:8000 in Chrome, Edge or Firefox. A desktop GPU is recommended; on phones choose **Graphics: Low**.

The menu shows the build number under the buttons (for example "Build 30 · Kashmir, Ladakh and Chapter 6"). If you still see an older build, reload the page without the cache (Ctrl+Shift+R).

## Controls

| Key | Action |
|---|---|
| W A S D, Shift | Move, sprint |
| Mouse | Look (click the world first) |
| Space | Jump, swim up |
| Q | Dive underwater |
| F | Get in or out of a vehicle; buy a ticket for a flight, ferry, train or bus; get off at a stop |
| G | Chat with the resident next to you |
| E | Story: talk, use, start a mission, skip dialogue, sleep |
| O | Story journal |
| V | Switch character (Explorer Kid, Raj, Priya) |
| R | Music on or off (or use the **Music** button on the screen) |
| B | Next song |
| 1–0, K, J, P | Call a car, motorbike, cycle, auto-rickshaw, bus, truck, speedboat, jet ski, helicopter or plane |
| C | Camera: behind, first person, selfie |
| M | Map with fast travel |
| N | Change the weather |
| U | Rain on or off (or use the **Rain** button on the screen; off by default) |
| T (hold) | Speed up time |
| H | Show or hide the help panel |
| F3 | Performance overlay: frame rate and the time each system takes |

## Story: The Navratna Map

An original adventure thriller told in GTA-style chapters and missions.

**Kabir Rao**, twelve, lives with his grandmother Aaji in *Rao Niwas*, a red-tiled Konkan house at the western edge of Sagar Nagar. His grandfather, the archaeologist Professor Ramnath Rao, vanished two years ago. Centuries ago a guild of craftsmen, the Kaarigar, hid nine relics across India, the **Navratna**, each guarded by a riddle on a hand-drawn map. Sikandar Malhotra, a smooth antiques dealer whose *Malhotra Heritage Exports* ships stolen heritage out of Konkan Bandar port with his gang, the Kaala Haath, wants that map. With his best friend **Pinky** (and her drone Chhotu) and **Inspector Meera Deshpande**, Kabir races Malhotra across India to find each relic first and bring Dadaji home.

| Chapter | Title | Where | Relic |
|---|---|---|---|
| Prologue | Monsoon Morning | Sagar Nagar & Konkan Bandar | Dadaji's map |
| 1 | The Moonlit Tomb | Agra | Moti, the pearl |
| 2 | Flutes of Braj | Vrindavan & Mathura (Prem Mandir) | Panna, the emerald |
| 3 | City of Winds | Jaipur | Manik, the ruby |
| 4 | The Eternal Flame | Banaras & Bihar | Pukhraj, the yellow sapphire |
| 5 | Clouds and Pines | Shimla, Mussoorie & Uttarakhand | Heera, the diamond |
| 6 | Roof of the World | Jammu, Kashmir & Ladakh | Neelam, the blue sapphire |
| 7 | Tea and Clouds | Darjeeling, Meghalaya & the North-East | Lehsunia, the cat's eye |
| 8 | Sands of Gold | Udaipur & Jaisalmer | Gomed, the hessonite |
| 9 | Silk and Sea | Bangalore, South India & Rameswaram | Moonga, the coral |
| Finale | The Sea Empress | Konkan Bandar Port | Dadaji |

**Playable now: the Prologue** (five missions):
1. *Monsoon Morning*: wake up at home, fetch milk from Shanti Stores, meet Pinky at the chai stall.
2. *Chacha's Tiffin*: a timed ride on the scooter to Sagar Nagar East bus stand.
3. *The Parcel*: a parcel from Dadaji is snatched at the gate; chase the thief's motorbike through the city.
4. *Night at the Port*: sneak into the container yard at night, photograph Malhotra's crates without entering the guards' torchlight, then escape.
5. *Dadaji's Map*: sleep, meet Inspector Meera, open Dadaji's trunk and find the Navratna map. Chapter 1 (Agra) unlocks.

**Playable now: Chapter 1, The Moonlit Tomb (Agra)**, four missions:
1. *City of the Taj*: take the train to Agra Cantt and find Rafiq Bhai, Dadaji's old friend, at his guest house in Taj Ganj.
2. *The Tail*: follow Bunty's scooter across Agra to a Kaala Haath meeting at the fort, staying close enough not to lose him and far enough not to be seen.
3. *Where the Emperor Looked*: find Dadaji's three carved marks inside Agra Fort while Malhotra's men search the lawns.
4. *Moonlight at the Taj*: at midnight under a full moon, slip through the guards' torchlight, climb the plinth, find the pearl at the north-east minaret, face Malhotra, and escape across the Yamuna in Rafiq's boat.

**Playable now: Chapter 2, Flutes of Braj (Vrindavan)**, four missions:
1. *Road to Braj*: Rafiq drives you up the Yamuna. Meet Murli, a flute-playing boatboy, at Keshi Ghat and follow him through the lanes to Goswami-ji at Banke Bihari.
2. *Monkey Business*: a Vrindavan monkey snatches Kabir's glasses. Chase it through the lanes and get them back, and spot Bunty hunting for you.
3. *Lights of Prem Mandir*: at the evening light show, cross the temple garden to Murli without Malhotra's men seeing you.
4. *Raas in Nidhivan*: float a diya at the Keshi Ghat aarti, then slip into Nidhivan at midnight, follow the sound of the flute to the hollow tulsi tree that hides the emerald, and escape by boat.

**Playable now: Chapter 3, City of Winds (Jaipur)**, four missions:
1. *Pink City*: Rafiq sends you west to Jaipur. Meet Inspector Meera, then study the Hawa Mahal and photograph the one jharokha whose lattice is closed.
2. *Shadow of the Sun*: at Jantar Mantar, wait for noon and stand on the meridian stone where the Samrat Yantra's shadow points.
3. *Race to Amber*: Malhotra's convoy is heading for Amber Fort. Beat his SUV up the hill road to the fort gate in Meera's jeep.
4. *Hall of Mirrors*: at night, sneak past the guards into Amber's Sheesh Mahal, find the star among a thousand mirrors that hides the ruby, face Malhotra and his helicopter, and escape into Maota lake to Meera at Kesar Kyari.

**Playable now: Chapter 4, The Eternal Flame (Banaras & Bihar)**, four missions:
1. *City of Light*: take the train to Varanasi Junction, walk down Dashashwamedh Ghat to Bhola the boatman, row north to Manikarnika and find Dadaji's mark on the river side of the leaning Ratneshwar temple.
2. *Seven Lamps*: at the evening Ganga aarti, find the one lamp of seven that burns gold and search under its platform without the priests or Malhotra's men noticing.
3. *Ganga Chase*: Bunty grabs the brass plate and runs for Ramnagar Fort in a speedboat. Catch him in Bhola's motorboat and stay alongside while Bhola reaches for it.
4. *Ruins of Nalanda*: drive Meera's jeep across the Malviya bridge into Bihar, meet the monk under the Bodhi tree at Bodh Gaya, search the cells of Nalanda's ruined monastery at night for the yellow sapphire, and lose Malhotra's men on the highway.

**Playable now: Chapter 5, Clouds and Pines (Shimla, Mussoorie & Uttarakhand)**, four missions:
1. *Queen of the Hills*: ride the toy train up to Shimla, meet Colonel Negi, Dadaji's school friend, by Christ Church on the Ridge, then race Bunty up the steps of Jakhoo hill to the letter Dadaji hid among the bells under the giant Hanuman.
2. *Gun Hill*: drive the hairpin road from Dehradun up to Mussoorie, ride the ropeway to Gun Hill at sunset, and read the Morse code that Dadaji flashes with his shaving mirror from across the valley.
3. *Deodar Lodge*: at midnight, slip past the torches of Malhotra's men to the east wing of the lodge among the deodars, find Dadaji's notebook, then run for Meera's jeep.
4. *Snows of Kedarnath*: cross Laxman Jhula at dawn, drive up the Ganga and the Mandakini valley to Gaurikund, trek through the snow from one warming fire to the next, and find the diamond under Bhim Shila before Malhotra's helicopter takes off.

**Playable now: Chapter 6, Roof of the World (Jammu, Kashmir & Ladakh)**, four missions:
1. *Paradise on Earth*: take the train to Jammu Tawi, drive Meera's jeep up the Banihal road and through the Jawahar Tunnel into the Kashmir valley, then sail across Dal Lake to find the houseboat with the blue lotus, where Rasool Chacha has Dadaji's riddle.
2. *Garden of Joy*: at dusk, climb the twelve terraces of Nishat Bagh past Malhotra's men to the spring at the top, then outrun Bunty's speedboat across the lake to Char Chinar.
3. *Over the Zoji La*: race a snowstorm over the Zoji La into Ladakh, find Angmo in Leh bazaar, and use her binoculars from the Leh Palace steps to spot Malhotra's jeeps on the Pangong road.
4. *Roof of the World*: at dawn, find the sapphire in the one chorten with a blue band below Thiksey, then chase Malhotra on a motorbike to the shore of Pangong Tso.

Chapter 7 (Darjeeling, Meghalaya & the North-East) is next.

Build 30 also fixes the music: pressing Play twice could start a second audio engine and stop the game.

### Jammu, Kashmir & Ladakh
North-west of the Himalaya, by train to Jammu Tawi, or with **Travel** in the journal once Chapter 5 is done:
- **Jammu**: Jammu Tawi station, the Raghunath Mandir with its gilded spires, and Bahu Fort on its hill.
- **Katra and Vaishno Devi**: the Darshani Deodi gate and the trek up Trikuta hill to the Bhawan and the holy cave.
- **The Banihal road**: hairpins over the Pir Panjal and the lit Jawahar Tunnel under the pass.
- **Srinagar**: the Jhelum with its bridges and old wooden houses, Lal Chowk's clock tower, Hari Parbat fort and the Shankaracharya temple on its hill.
- **Dal Lake**: rows of carved houseboats, shikaras gliding past, the shikara ghat on the Boulevard, floating gardens, Char Chinar island and the white Hazratbal shrine.
- **Nishat Bagh**: the Mughal garden's twelve terraces with flower beds, a water channel, fountains and autumn chinars.
- **Gulmarg and Sonamarg**: the meadow huts, St Mary's church and the gondola, and Sonamarg's tents.
- **Ladakh**: the Zoji La, Leh with its palace, bazaar and Shanti Stupa, golden poplars along the Indus, Thiksey monastery and its chortens, Khardung La, and the blue water of Pangong Tso.

### The Himalaya: Shimla, Mussoorie & Uttarakhand
North of Agra over a new Yamuna bridge, by train to Haridwar Junction, or with **Travel** in the journal once Chapter 4 is done:
- **Haridwar**: Har Ki Pauri with its stepped ghats, clock tower island and footbridge, the evening diyas on the river, and the Mansa Devi temple on its hill with a ropeway.
- **Rishikesh**: the Laxman Jhula and Ram Jhula suspension bridges, the thirteen-storey Tera Manzil temple, the Parmarth ashram ghat, and rafts on the Ganga.
- **Dehradun**: the Doon valley, the clock tower and the red-brick Forest Research Institute.
- **Mussoorie**: the Mall from Library Chowk to Kulri, Christ Church, the Landour clock tower, Gun Hill with its stalls, telescope and ropeway, Kempty Falls, and Deodar Lodge in the forest across the valley.
- **Shimla**: the Ridge with Christ Church, Scandal Point, the Gaiety theatre and houses stacked down the slopes, the Viceregal Lodge, and the giant Hanuman of Jakhoo with its monkeys.
- **The toy train**: the narrow-gauge line from Kalka up to Shimla over stone arch bridges.
- **Kedarnath**: the stone temple under snow peaks, Bhim Shila, the trek from Gaurikund with porters' fires, and snow that falls above the tree line.
- Pine and deodar forests, hairpin roads with traffic, and air that gets colder as you climb.

### Banaras & Bihar
East of Agra by the Grand Trunk road, by train to Varanasi Junction, or with **Travel** in the journal once Chapter 3 is done:
- **The ghats**: eleven stepped ghats along the curve of the Ganga from Panchganga to Assi, with real step-by-step stairs you can walk, cane umbrellas, platforms at the water and moored boats, below a wall of colourful palaces: Darbhanga, Chet Singh, the Nepali temple, Kedareshwar.
- **Dashashwamedh Ghat**: the evening Ganga aarti on seven platforms, with priests, brass lamps and a crowd on the steps.
- **Manikarnika**: the burning ghat with log stacks, pyres, smoke and the eternal flame, and the leaning Ratneshwar temple at the water.
- **Kashi Vishwanath**: the gold shikhara and its corridor to the river, in the old city of narrow galis and thousands of houses with roof tanks.
- **Malviya bridge**: the double-deck truss bridge over the Ganga; **Ramnagar Fort** on the far bank; **Varanasi Junction** station.
- **Sarnath**: the Dhamek Stupa in a deer park.
- **Bodh Gaya**: the Mahabodhi temple with its tower, stone railing, the Bodhi tree hung with prayer flags, and a seated Buddha.
- **Nalanda**: the red-brick ruins of the great university: monastery quadrangles, rows of cells and the Sariputta stupa.
- Pilgrims and monks, rowing boats on the river, monkeys, deer at Sarnath, and traffic of autos, bikes and cars.

### Jaipur
West of Agra by the Agra–Jaipur road (or the M map):
- **Hawa Mahal**: the pink sandstone "Palace of Winds", five storeys of honeycomb jharokhas with tiny latticed windows and domed chhatris.
- **Jantar Mantar**: the stone observatory with the giant Samrat Yantra sundial and its meridian line.
- **City Palace**: courtyards, cream and pink pavilions with chhatris beside the old city.
- **Pink City walls**: crenellated walls with gates around the old city grid, its houses tinted terracotta pink.
- **Jal Mahal**: the water palace floating in Man Sagar lake.
- **Nahargarh Fort**: on the ridge above the city, with walls running along the hills.
- **Amber Fort**: an ochre hill fort above Maota lake, reached by a winding ramp: terraces, Ganesh Pol, Diwan-i-Aam, the mirrored Sheesh Mahal, ridge walls and the Kesar Kyari garden island.

### Vrindavan
Up the Yamuna from Agra (by the Agra–Vrindavan road, or the M map):
- **Prem Mandir**: white marble on a stepped plinth, two storeys of carved pillars, a great central dome with a gold kalash, side domes and rows of chhatris, in gardens with flower beds, fountains, water channels, a Govardhan hill and a grand arched gate. After dark its marble washes slowly through pink, blue, green, gold and violet.
- **Banke Bihari Mandir**: a pink sandstone façade with arches, jharokhas, chhatris, a shikhara and saffron flags on a busy square in the old town.
- **ISKCON Krishna-Balaram Mandir**: three white shikharas with gilded kalash and saffron flags above a pillared hall.
- **Keshi Ghat**: sandstone steps down into the Yamuna below a row of arched pavilions crowned with chhatris.
- **Nidhivan**: a walled grove of low, twisted tulsi trees around the little Rang Mahal, where by legend Krishna dances every night.
- Pilgrims in saffron and white, troops of monkeys, cows in the lanes, and a town of warm-toned houses.

### Agra
Agra is its own region of the map, reached by train from Sagar Nagar East bus stand (press E at the blue marker or the travel point) or with **Travel** in the journal (O). The minimap and the M map switch to Agra while you are there.
- **The Taj Mahal**, built to its real proportions: the red sandstone riverfront terrace above the Yamuna, the 95 m marble plinth with a staircase you can climb, the chamfered mausoleum with its great iwans and calligraphy, the drum, the onion dome and gilded finial, four chhatris, four minarets with balconies, the char bagh with its reflecting channel, fountains and cypress avenues, the raised marble tank, the red sandstone mosque and jawab with white domes, the enclosure walls and corner pavilions, and the Great Gate with its row of chhatris that you walk through.
- **Agra Fort**: red sandstone walls with crenellations and round bastions on a rise by the river, the Amar Singh Gate with tile work and chhatris, the Diwan-i-Am's pillared hall, the white marble Khas Mahal with golden roofs, and the Musamman Burj looking out at the Taj.
- **Life in Agra:** tourists in saris, kurtas and travel clothes strolling the Taj garden and posing for photos by day; troops of monkeys at the fort gate, the Taj's walls and the bazaar that scatter when you run at them; autos, bikes, cars and a bus on the Taj road; fishing boats on the Yamuna; Mehtab Bagh, the moonlight garden across the river.
- **Old Agra:** the Jama Masjid facing the fort, red sandstone with its white chevron-striped domes and a grand stair; Kinari Bazaar, a street of stalls under striped awnings; Mughal chhatris on the old city's rooftops; buildings in sandstone, ochre and terracotta tones; the Jahangiri Mahal and Delhi Gate in the fort.
- **The Taj garden:** box hedges and flower beds in the Mughal pattern, a low marble tank with a lotus fountain and the marble bench in front of it, fine fountain jets along the channel.
- **Night:** a full moon and a deep-blue starry sky (everywhere in the game), with the Taj's marble catching the moonlight.
- **Agra city** with low-rise streets, traffic and people; **Agra Cantt** station with a train at the platform; **Rafiq Guest House** in Taj Ganj; the Yamuna Kinara road from the fort to the Taj; the Braj plains with mustard and wheat fields, sandy riverbanks and the Aravalli foothills to the south-west.

**How missions work:** a blue marker shows where the next mission starts; press **E** there. A yellow beam marks your objective (also on the minimap and the M map). E talks, uses things and skips dialogue; **O** opens the story journal with the illustrated Navratna map. Failed missions retry from the last checkpoint. Progress and money are saved in the browser; sleeping in your bed at home saves too.

**Home:** Rao Niwas has a verandah with a swing, a living room with Aaji's diwan, a bedroom with your bed, desk and Dadaji's trunk, a yard with a tulsi planter, palms, a scooter and a cycle, and a lane to the city road. The roof lifts away while you are indoors.

## What is in the world

### Cities and people
- **Sagar Nagar**, a river city, and **Konkan Bandar**, a port town, with Blender-built apartment blocks, chawls and office towers, street props (chai carts, paan shops, hoardings, poles with wires, bus stops), parks and a temple.
- **Ghibli-inspired character art:** every character is drawn in a hand-painted anime style, with soft two-tone cel shading, a warm rim light on skin, thin ink outlines, and big warm-brown anime eyes with sparkles. The Explorer Kid has a reshaped anime face (softer rounded cheeks, a small chin and nose, a small rosy mouth), soft clumped hair that frames the face under the cap, round glasses sized to the eyes, and a storybook palette: red cap, round glasses, cream shirt, navy shorts, mustard scarf and an olive backpack.
- **Choose your character** with the buttons on the menu: the *Explorer Kid* (red cap, round glasses, scarf and backpack), *Raj* or *Priya*. **New outfit** changes their clothes, and **V** switches character during play.
- All characters are rigged in Blender with a 19-bone skeleton. They blink, smile, talk with moving mouths, raise their eyebrows, and their hair, braids, scarves and backpacks swing as they move. Animations include walk, run, idle breathing, jump, swim, sit, ride, dance, talk, wave, eat and sleep.
- **Daily life:** thirty named residents, each with a home, a job, a personality and a schedule that follows the in-game clock:
  - night: asleep indoors, or outside on a charpai on hot nights
  - 6–7 am: jogging in the park, early chai
  - morning: chai crowds at five popular stalls, each run by a resident chaiwala
  - day: work and a lunch break at a food stall
  - evening: park strolls and chai with friends
  - 7:30–10 pm: the **garba festival** in the park, with string lights, a dhol player and residents dancing in a circle
  - travellers walk to the city bus stop to catch the bus to the other city
- **Conversations:** residents chat in speech bubbles in Hinglish (with English underneath) about chai, cricket, prices, the weather, traffic fines and travel plans. Press **G** to talk to anyone; they answer in character from their own life and plans, and have scripted answers ready when AI chat is not available.

![Garba festival](docs/screenshots/garba-festival.jpg)

### Traffic, police and the army
- Cars, police cars and SUVs have real windows: tinted, reflective glass for the windscreen, the side windows and the rear window.
- Left-hand traffic with signal-controlled junctions (green, amber, all-red), traffic police at booths, and fines (challans) for jumping a red light or speeding, paid from your wallet.
- An army convoy patrols the highway to the Himgiri mountains.

### Air
- **Sagar Nagar Airport** and **Konkan Bandar Airport**, each with a terminal, jet bridges, an apron and stair trucks.
- Bharat Air passenger jets and a Bharat Cargo freighter fly scheduled flights between the two airports, with taxiing, take-off, separate air corridors and landing. Buy a ticket at the terminal (₹2,499) and fly as a passenger.

### Sea
- A container port at Konkan Bandar: a quay with three working ship-to-shore cranes that unload a berthed container ship into a yard of more than 1,200 containers.
- Cargo ships calling at the port and passing on the shipping lane, Konkan fishing boats, and two passenger ferries between the cities' ferry wharves (₹180).
- The ocean has rolling swell, whitecaps, ship wakes, a calmer surf zone and rougher seas in storms.

![Ferry wake](docs/screenshots/ferry-wake.jpg)

### Rail and road
- The **Konkan Coast Line**: a double-track railway from Sagar Nagar East to Konkan Bandar Central with a halt at Kheda Road, graded at no more than 2.6 % with cuttings and embankments.
  - **Konkan Local**: 9-car suburban train, stops everywhere (₹20).
  - **Bharat Bullet**: 8-car high-speed train, non-stop at up to 190 km/h (₹450).
- Stations with buildings, covered platforms and bilingual name boards; passengers board and leave the trains.
- The **NH 66 Coastal Highway** with link roads into both cities' street grids, road signs and street lamps. Intercity buses run from one city centre to the other via both station bus stands (₹35).
- The older mountain line runs from Sagar Nagar Junction to Himgiri Road.

![Bharat Bullet](docs/screenshots/bharat-bullet.jpg)

### Nature and weather
- Sixteen kilometres of terrain: snow peaks, sal forest, farmland, rivers, beaches and a reef, with animals, birds, dolphins, a whale and fish.
- A full day and night cycle.
- **Weather follows the real-world season** for today's date on the Konkan coast and changes every few in-game hours: monsoon rain and thunderstorms with lightning from June to September, mild post-monsoon days, cool winters with morning fog, and hot hazy summers with pre-monsoon storms in May. Temperatures follow the season too. Rain is **off by default**: with it off, rain and storms become cloudy skies. Turn it on with **U** or the **Rain** button.

### Music
- Six original songs in Bollywood film styles are generated live by the game (tabla and dhol rhythms, a tanpura drone, harmonium chords, sitar and santoor plucks, a bansuri flute): *Sagar Nagar Nights*, *Bullet Train Bhangra*, *Garba Raat*, *Monsoon Dil*, *Konkan Express* and *Chai Pe Charcha*. Music is off by default; turn it on with **R** or the **Music** button.

## Performance

- The game starts on **Graphics: Medium** (Low on phones). High raises resolution and shadow detail.
- Shaders are compiled when you press Play, so the first seconds of play do not stutter.
- An automatic governor watches the frame rate. It waits out the first 8 seconds and ignores single stutters. On a sustained frame rate below about 38 fps it first switches off bloom, then reduces shadow detail and the number of detailed people, and only then lowers the resolution, in small steps and never below 85 %. When there is headroom again it restores the resolution, then shadows and people, then bloom.
- **Level of detail everywhere:**
  - People: only the nearest are drawn and animated in full, faces animate only up close, only the closest few cast shadows.
  - Trees: full models (and their shadows) only in the area around the camera, cheap models further out.
  - Blender buildings and street props: anything behind the camera is skipped, and small details such as railings, window frames, gates and water tanks are drawn only up close.
  - Whole models (vehicles, boats, aircraft, trains, terminals, stations) further away than their size warrants are skipped entirely.
  - Static parts of every model that share a material are merged into one mesh when the model loads (a terminal goes from 97 draw calls to 7).
- Together these cut triangles per frame from about 3.7 million to under 2 million with shadows, and halve the render time on an integrated GPU.
- Press **F3** in the game to see the frame rate and the cost of each system.

## CI/CD

- **CI** (`.github/workflows/ci.yml`) runs on every push and pull request: it checks that the game's JavaScript parses, that every model the game loads exists, that every model is valid glTF 2.0 with an intact embedded buffer, and that no file is near GitHub's size limit. Run the same checks locally with `node scripts/check-game.mjs`.
- **CD** (`.github/workflows/deploy.yml`) runs after CI passes on `main`:
  - **package** builds the playable site and attaches it to the run as **bharat-open-world-site** (Actions → the Deploy run → Artifacts). Unzip it and serve it with any static web server.
  - **pages** publishes the same site to GitHub Pages. Pages needs a public repository (or a paid plan for private ones): enable it once under *Settings → Pages → Source: GitHub Actions*. While the repository is private this job is skipped.

## Repository layout

```
index.html                 the whole game (HTML, CSS and JavaScript in one file)
.github/workflows/          CI checks and the GitHub Pages deployment
scripts/check-game.mjs     the checks CI runs
models/                    3D models exported from Blender (glTF as .json with embedded data)
  char_*_b22.json          rigged characters: hero kid, townsman, townswoman
  veh_*.json               cars, auto-rickshaw, bus, truck, motorbike, police, army
  air_*.json               airliner, freighter, terminal
  ship_*.json, port_*.json ferry, container ship, quay crane; boat_fishing.json, ferry_terminal.json
  rail_*.json, bus_stand.json  trains, station, platform canopy, bus stand
  apartment_*.json, chawl_c.json, office_tower.json, prop_*.json, traffic_signal.json, police_booth.json
blender/
  SagarNagar_City.blend    every game model in one Blender file (cities, vehicles, aircraft, ships, trains, characters)
  CH_Hero_Ghibli.blend     the Explorer Kid with the Ghibli-style face and hair (rig, mesh with expression shapes, metaball hair source)
  SagarNagar_ApartmentA.blend, SM_SagarNagar_ApartmentA.*  the first building, with an FBX/GLB export for Unreal Engine
  ApartmentA-README.md     notes on importing that building into Unreal Engine 5
  Textures/                PBR textures for the buildings
  scripts/                 Python scripts that build the textures and the apartment kit in Blender
docs/
  Bharat-Living-Simulation-Design-Document.(docx|pdf)  the design document
  screenshots/             pictures from the game
prototype/bharat-sim.html  the first simulation prototype
```

## How the assets are made

1. Models are built in **Blender 4.5** from Python (meshes, materials, rigs, shape keys for facial expressions).
2. They are exported as glTF binary (`.glb`), then converted to glTF JSON with the binary data embedded, so every asset is a single `.json` file that any static web host can serve.
3. The game loads them with three.js `GLTFLoader`. Buildings and props use instancing with a level-of-detail switch to simple boxes in the distance; characters are cloned with `SkeletonUtils` and their bones are driven by procedural animation.

When you change a character model, export it again and bump `CHAR_V` and the file names (`char_*_b<version>.json`) so browsers do not keep an old copy.

## Technology

- [three.js](https://threejs.org/) r160 (MIT licence), loaded from the jsDelivr CDN
- Web Audio for the sound effects and the generated music
- Blender 4.5 for every model

## Known limits

- The world is large and detailed; on low-end laptops and phones use **Graphics: Low**.
- AI chat with residents works when the game runs as an artifact on claude.ai and the viewer allows it. Everywhere else (GitHub Pages, a local server) residents answer with their scripted lines.
- There is no save system yet beyond the chosen hero and the music setting, which are kept in the browser.
