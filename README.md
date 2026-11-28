# Collision Avoidance Simulator

**CPA / TCPA 3D with live COLREG rule checking** · Made by Om Bhabal

![Offline ready](https://img.shields.io/badge/offline-ready-2E9E6B) ![Single file](https://img.shields.io/badge/single%20file-index.html-1E6FD9) ![Three.js](https://img.shields.io/badge/Three.js-r128-12304F)

Practise avoiding collisions at sea. You steer your own ship, watch the other vessels on the **radar** and in the **3D sea view**, and the simulator tells you in plain words whether you are following the Rules of the Road (COLREGs).

![Day view of the simulator with own ship and targets](docs/images/01-day-view.png)

> **Training aid.** The simulator uses simplified rule tests to help you learn. It is not an official COLREG assessment or certification.

## Contents

1. [Quick start](#1-quick-start)
2. [The screen at a glance](#2-the-screen-at-a-glance)
3. [Camera, environment and current](#3-camera-environment-and-current)
4. [Your ship and other ships](#4-your-ship-and-other-ships)
5. [Radar and ARPA](#5-radar-and-arpa)
6. [Rules tab and manoeuvre evaluation](#6-rules-tab-and-manoeuvre-evaluation)
7. [Moving ships by hand](#7-moving-ships-by-hand)
8. [Status colours and roles](#8-status-colours-and-roles)
9. [Ship behaviour](#9-ship-behaviour)
10. [Sound signals, ship flags and training](#10-sound-signals-ship-flags-and-training)
11. [Controls cheat-sheet](#11-controls-cheat-sheet)
12. [Help and tips](#12-help-and-tips)

---

## 1. Quick start

1. **Open the folder** in VS Code. It needs `index.html` (everything is inside it). `colreg.json` is optional.
2. **Start it.** Right-click `index.html` and choose **Open with Live Server**, or just double-click the file.
3. **Practise.** Press `Space` to start or pause and `R` for a new random scenario. Change your own course and speed to clear every target.

```
YourFolder/
├── index.html        the simulator (everything is inside)
├── colreg.json       optional: full COLREG data (built-in 9-state set is used if missing)
└── docs/images/      pictures used by this README
```

> **Tip.** After the one-time Three.js embed step, the whole simulator works **offline** from one file of about 7.4 MB.

### Make it work offline (one-time step)

The 3D view uses Three.js **r128**. To embed it so no internet is needed:

1. Save <https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js> as `three.min.js` next to `index.html`.
2. Run: `python embed_three.py three.min.js index.html` (use `python3` or `py` if `python` is not found).
3. When it prints `three.js r128 embedded`, you can delete `three.min.js` and `embed_three.py`.

> **Note.** Use Live Server or another local server if you want `colreg.json` to load. Browsers block `fetch` of local files on a plain double-click, and the simulator then uses its built-in COLREG set.

## 2. The screen at a glance

![Night view with CPA line to a target](docs/images/02-night-view.png)

| Part | What it is for |
|---|---|
| **3D sea view** | The main picture. Switch between Orbit (from outside), Chase (behind your ship) and Bridge (from the wheelhouse). |
| **Control panel** | Camera, environment, sea state, current, your own ship's sliders and the selected-vessel panel. |
| **Radar / ARPA** | Top-down radar with vectors and a table of tracked targets: bearing, range, CPA and TCPA. |
| **Rules tab** | Tells you if you are following the rules, at risk, or not following them, with the reason. |
| **Scenarios** | Ready-made training situations; **Random** is the Reset button. |

## 3. Camera, environment and current

<img src="docs/images/03-camera-controls.png" alt="Camera and environment controls" width="300" align="right">

- **Camera** switches Orbit, Chase and Bridge. Drag to turn and tilt, use the wheel or pinch to zoom. Right-drag or Shift-drag slides the camera over the sea.
- **Environment, Sea state and Moon** change the picture only. They never change positions, speeds or CPA/TCPA.
- **Current** and **Current set** are the same current as the scenario Current sliders. Change one and the other follows. It moves the water **and** carries every ship under way.
- A current that does not match a preset shows as, for example, **2.3 kn (set elsewhere)**.

<br clear="all">

> **Good to know.** Two ships under way are carried alike, so their relative motion does not change. CPA and TCPA **do** change against an anchored or aground vessel, which stays put.

## 4. Your ship and other ships

<img src="docs/images/04-own-ship-sliders.png" alt="Own ship sliders" width="280" align="right">

- **Own ship:** use `Up` / `Down` for speed (±0.5 kn, `Shift` for 2 kn) and `Left` / `Right` for course (1°, `Shift` for 5°). Or use the Own course and Own speed sliders.
- **Selected vessel:** pick any ship, including your own, then set its type, condition, special status and activity. The **Course** and **Speed** sliders steer the selected vessel. For your own ship they are the same as the Own sliders and stay in sync.
- Sliders lock only for a vessel that has collided or run aground (until Reset). Anchored or not-making-way vessels are held at 0 kn.

<img src="docs/images/05-selected-vessel.png" alt="Selected vessel panel" width="280">

## 5. Radar and ARPA

<img src="docs/images/06-radar.png" alt="Radar display" width="230" align="right">

The radar shows the same ships as the 3D view. The vector is the distance travelled over the ground in the chosen time. The **dashed ring** is your CPA limit.

Risk colours are always paired with a symbol or word: `o` safe, `!` caution or danger, `x` collision risk.

You can **drag ships** on the radar to set up your own situations. Untick **Drag ships** if you want a finger on the radar to scroll the page instead.

<br clear="all">

The **ARPA table** lists every tracked target: bearing, range, course, speed, CPA, TCPA and risk. The text under it names the encounter, your role (for example **GIVE-WAY, R15/R16**) and what the rules expect you to do. **Alerts** list the current warnings, such as a predicted collision.

| ARPA targets | Alerts |
|---|---|
| ![ARPA target table](docs/images/07-arpa-table.png) | ![Alerts](docs/images/08-alerts.png) |

## 6. Rules tab and manoeuvre evaluation

Tap the **Check rules** chip to open the Rules tab. It judges your own actions and says whether you are **following the rules**, **at risk**, or **not following them**, with the rule numbers.

**Manoeuvre evaluation** lets you try a course or speed change on the ARPA first and see the new CPA and TCPA before you commit.

| Rules tab | Manoeuvre evaluation |
|---|---|
| ![Rules tab](docs/images/09-rules-tab.png) | ![Manoeuvre evaluation](docs/images/10-manoeuvre-evaluation.png) |

Give-way and stand-on labels appear only when there is a risk of collision. A safe target shows **no risk yet (CPA x.xx nm)** in the encounter table.

<img src="docs/images/11-encounter-table.png" alt="Encounter table with safe targets" width="380">

## 7. Moving ships by hand

You can **drag any ship, including your own**, in the 3D view (Orbit and Chase) and on the radar. This is perfect for setting up your own practice situations.

1. **Press.** Click or touch a ship. A quick tap only selects it.
2. **Drag.** Carry it anywhere. It may pass over land and other ships without a crash.
3. **Drop.** Let go. The simulator judges the spot straight away.

![Dragging a ship in the 3D view](docs/images/12-dragging-ships.png)

| Where you drop it | Result |
|---|---|
| Open, deep water | It stays there. Rules, CPA and TCPA update at once. |
| Land, shallow water or a hazard | It **runs aground** at the edge and is locked. |
| A pier or other structure | An **allision**: logged as such, the ship is aground and locked. |
| On top of another ship | A **collision**. Both ships stop and are locked. |

> **Important: locked ships.** A ship that has collided or run aground cannot be dragged or given orders until you press `R`. This is the **only** time your own ship is locked. A message always tells you why. In Bridge view you are the camera, so your own ship can only be selected there.

| Collision | Aground |
|---|---|
| ![Collision between own ship and T3](docs/images/13-collision.png) | ![Own ship aground](docs/images/14-aground.png) |

## 8. Status colours and roles

| Status | What it means |
|---|---|
| 🟢 **SAFE** | CPA is bigger than your CPA limit. Nothing to do. |
| 🟡 **CAUTION** | CPA is inside your limit, but TCPA is beyond the alarm time. Plan ahead. |
| 🟠 **DANGER** | CPA is inside your limit and TCPA is within the alarm time. Act now. |
| 🔴 **COLLISION** | A collision is predicted inside the collision zone and it is close. |
| ⚫ **COLLIDED** | The hulls have touched. |

| Role | Meaning |
|---|---|
| **GIVE-WAY** | Keep out of the way. Act **early** with a change big enough to be seen. |
| **STAND-ON** | Keep your course and speed; act only if the other ship does not give way. |
| **KEEP CLEAR** | The other ship is at anchor or aground. Pass at a safe distance. |

In **restricted visibility**, ships that cannot see each other follow **Rule 19** instead of the normal give-way / stand-on rules.

## 9. Ship behaviour

| Vessel | Turning radius | Max turn rate | Speed lost in a turn |
|---|---|---|---|
| Large ship | 2.0 lengths | 60°/min | up to 30% |
| Tug | 1.6 lengths | 90°/min | up to 20% |
| Fishing vessel | 1.8 lengths | 120°/min | up to 20% |
| Sailing vessel | 2.0 lengths | 90°/min | up to 15% |

- **Turning** depends on speed: rate of turn = speed through water ÷ turning radius. A ship with no way on cannot turn, but it keeps your course order.
- **Speed** builds slowly. A large ship takes about 7.7 min to reach 10 kn and 12.6 min to reach 15 kn, and about 9.7 min (1.3 nm) to stop from 20 kn.
- **Avoidance** always works from the **ordered** speed, never from the speed reduced by a turn, so a ship recovers its speed after the turn.
- **Wakes** grow stronger and longer with speed up to about 20–25 kn. A stopped, anchored or aground ship has none.

![Ships at different speeds with different wakes](docs/images/15-wakes.png)

## 10. Sound signals, ship flags and training

The panel called **Sound & Signal Flags** has three tabs: **Sound signals**, **Signal flags** and **Training**. Use it to learn the whistle signals of COLREG Rules 32–37 and the flags of the International Code of Signals. It is built from those rules and simplified for teaching.

| Sound signals tab | Signal flags tab | Training tab |
|---|---|---|
| ![Sound signals tab](docs/images/16-sound-signals.png) | ![Signal flags tab](docs/images/17-signal-flags.png) | ![Training tab](docs/images/18-training.png) |

### 10.1 Sound signals tab

- Choose the **Sounding vessel**: your own ship or any target.
- Choose a **Rule**: 32 Definitions, 34 Manoeuvring and warning, 34(c) Overtaking in a narrow channel, 34(e) Bend signal, 35 Restricted visibility, 35 At anchor and aground, 36 Attracting attention, 37 Distress signals.
- For Rule 35, also pick the **Rule 35 situation**, for example power-driven making way, power-driven stopped, sailing vessel, fishing, towing or pushing, at anchor (under or over 100 m), or aground.
- Click a signal button. The panel shows the signal name and rule, whether it is **mandatory** or **optional**, what it means, who gives it, the sound pattern and how long it plays.
- Press **Sound signal** to hear it. Tick **Repeat at the rule interval** to repeat it, **Stop all** to silence everything, and use **Volume** and **Mute** as needed.
- **Hear** chooses what you hear: no vessel, own ship, own ship and selected vessel, or all within hearing range.

Rule 34 manoeuvring signals, as shown in the simulator:

| Button | Rule | What it means | Plays for |
|---|---|---|---|
| One short blast | 34(a), mandatory | I am altering my course to starboard. | 1.0 s |
| Two short blasts | 34(a), mandatory | I am altering my course to port. | 3.0 s |
| Three short blasts | 34(a), mandatory | I am operating astern propulsion. This does not mean the vessel is necessarily making sternway. | 5.0 s |
| Five or more short and rapid blasts | 34(d), mandatory | Danger / doubt signal: I do not understand your intentions, or I doubt that enough action is being taken to avoid collision. | 2.8 s |
| Light flashes (optional) | 34(b), optional | Any whistle signal may be supplemented by light flashes with the same meanings (visual, no sound). | none |
| Whistles more than 100 m apart | 34(f), definition | Use one whistle only for manoeuvring and warning signals. | none |

> **Note.** Sound starts after your first click or key press (a browser rule). Signals play in real time: a short blast is about 1 second and a prolonged blast about 5 seconds.

### 10.2 Signal flags tab

- Pick the **Vessel** whose flags you want to work with (own ship by default).
- Find a flag by browsing the grid, or type a letter, name or meaning in **Search**.
- Click a flag to see its name, letter, Morse code, **meaning**, how it is used with numerals, where it is flown, and its design. For example, flag **A (Alfa)** means "I have a diver down; keep well clear at slow speed."
- Press **Add to hoist** to hoist the flag on the selected vessel and **Lower all flags** to take them down. The **Hoist on own ship (top to bottom)** list shows what is flying.

### 10.3 Training tab

- Press **New quiz** for a quiz of 10 questions. The heading shows your question number and **score**.
- Questions use flags and sound signals, for example "What does the group A over C mean?" or "Which signal is the doubt or danger signal (Rule 34(d))?". Some have a **Play the signal** button so you can listen first.
- Choose an answer, then press **Next question**.
- The **Signal history (simulated time)** table lists signals you have sounded, with the time, vessel, signal, rule or code and meaning.

> **Good to know.** Training questions do not change the simulation and are not written to the signal history. Distress signals and training demonstrations are labelled, so they are never mistaken for a real distress call. The reference is simplified for teaching; for legal wording use the official COLREGs and the International Code of Signals.

## 11. Controls cheat-sheet

| Key | What it does |
|---|---|
| `Space` | Start / pause |
| `R` | Reset with a new random scenario |
| `N` | Day / night |
| `H` | Hide / show the panel |
| `Esc` | Close panels |
| `1` `2` `3` | Orbit / Chase / Bridge view |
| `C` | Centre the view on your ship |
| `W` `A` `S` `D` | Move the camera (hold `Shift` for fast) |
| `F` / `0` | Zoom to selected ship / fit all |
| `+` / `-` | Zoom in / out |
| `Q` / `E` | Roll the picture |

## 12. Help and tips

| If this happens | Try this |
|---|---|
| I cannot move a ship | It has probably collided or run aground. Press `R` to reset. |
| The 3D view is blank | Embed Three.js r128 (one-time step) or check your internet, then reload. |
| I cannot see my ship | Press `C` to centre, or `0` to fit all ships. |
| Arrow keys move the camera | Tick **Arrow keys control my ship**. |
| No sound | Click the page once; browsers block sound until you do. |
| `colreg.json` is ignored | It must be named exactly `colreg.json` and sit next to `index.html`. Use Live Server, not a plain double-click. |

### What is new in this version

- Your own ship can be dragged in 3D and locks only after a collision, allision or grounding.
- Realistic turning and speed: turn rate depends on speed, turns cost speed, and acceleration and stopping are slower and more lifelike.
- One shared current for the 3D panel and the scenario panel; scenarios no longer inherit the previous current or wind.
- Role labels appear only when there is a risk; stand-on actions are judged when they began.
- Speed-dependent wakes, corrected help text, and a smaller file (the ocean sound is re-encoded at 128 kbps).

---

Rule text inside the simulator is paraphrased for study. For legal wording always use the official IMO text of the 1972 COLREGs.
