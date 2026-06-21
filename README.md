# nao_dance2_pkg

**NAO Humanoid Robot Dance Routine — Indoor Stage**

A choreographed 5-movement dance routine for the NAO H25 V5.0 robot
performed on an indoor parquet stage with wall boundaries.

---

## Dance Routine Summary

| # | Movement | Limbs | Motion File(s) |
|---|---|---|---|
| 1 | March Forward and Back (x2) | Both legs + both arms | Forwards50 + Backwards (pre-built, sequenced x2) |
| 2 | Tai Chi Flow | Both arms + both legs + torso | TaiChi (pre-built) |
| 3 | Grand 180 Spin | Both legs + both arms + torso | TurnLeft180 (pre-built) |
| 4 | Side Step and Kick Combo | Both legs + both arms | SideStepLeft + Shoot (pre-built, sequenced) |
| 5 | Wave and Wipe Finale | Right arm + head | HandWave + WipeForehead (pre-built, sequenced) |

**Declaration:** All individual motion sequences use pre-built `.motion` files
provided by Cyberbotics/Webots for the NAO robot. The choreography,
sequencing, timing, repetition logic, and LED visual effects are original
work by the author.

---

## Environment

Unlike a stadium, this project uses an **indoor stage** with:
- Parquet wood floor (dance studio aesthetic)
- Three white walls (back, left, right)
- Empty office background texture
- Camera following the robot from behind

---

## How to Run

```bash
export WEBOTS_HOME=/usr/local/webots

# Install controller
sudo mkdir -p /usr/local/webots/projects/robots/softbank/nao/controllers/nao_dance2
sudo cp ~/dance_ws2/src/nao_dance2_pkg/controllers/nao_dance2.py \
  /usr/local/webots/projects/robots/softbank/nao/controllers/nao_dance2/

# Launch
webots ~/dance_ws2/src/nao_dance2_pkg/worlds/nao_indoor_stage.wbt
```

---

## Git Commit History

```
commit 1  — "Initial commit: create ROS 2 package skeleton"
commit 2  — "Add indoor stage world with parquet floor and walls"
commit 3  — "Add launch file to start Webots with indoor stage"
commit 4  — "Add controller scaffold: motion loading and LED init"
commit 5  — "Implement Movement 1: March Forward and Back"
commit 6  — "Implement Movement 2: Tai Chi Flow (both arms and legs)"
commit 7  — "Implement Movement 3: Grand 180 Spin (full body)"
commit 8  — "Implement Movement 4: Side Step and Kick Combo"
commit 9  — "Implement Movement 5: Wave and Wipe Finale"
commit 10 — "Final tidy-up: LED effects, repeat logic, add README"
```

---

## GitHub
https://github.com/AliAhmedKhan1234/nao_dance2_pkg

---

## License
MIT
