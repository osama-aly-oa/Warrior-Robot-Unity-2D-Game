# Warrior Robot

[![Warrior Robot sprite animation followed by Level 1 gameplay](docs/media/warrior-robot.gif)](docs/media/warrior-robot.mp4)

**[Watch the demo · 0:38](docs/media/warrior-robot.mp4)** · [Controls](#controls) · [Run in Unity](#run-in-unity) · [Project checks](#project-checks)

The opening animation uses the robot’s original sprites. Recorded Level 1 gameplay with sound starts at **0:08**.

## Stop to shoot or keep moving?

Warrior Robot is a Unity 2D platformer with five rooms across two levels. The robot can clear saws and spikes on the run, but it has to stop on solid ground to fire. Against a patrolling enemy, the timing of a landing matters as much as the jump itself.

## Controls

| Action | Input |
|---|---|
| Move | A / D or ← / → |
| Jump | Space. Release early for a shorter jump. |
| Fire | Hold the left mouse button while standing still on the ground, away from walls. |
| Pause or resume | Esc in Level 1 |

## Level 1

| Stand still to fire | Time the landing |
|:---:|:---:|
| ![Firing across spikes at a ranged enemy](docs/media/combat.jpg) | ![The robot on a platform between two saws](docs/media/platforms.jpg) |

## Inside the game

- **Jump timing.** [PlayerMovement](Assets/Scripts/Player/PlayerMovement.cs) checks for ground and walls with 2D box casts. The [player prefab](Assets/Prefabs/Player/Player.prefab) allows a quarter-second grace period after leaving a ledge.
- **Combat.** [PlayerAttack](Assets/Scripts/Player/PlayerAttack.cs) reuses projectiles from a pool. [Melee](Assets/Scripts/Enemy/MeleeEnemy.cs) and [ranged](Assets/Scripts/Enemy/RangedEnemy.cs) enemies have separate attack behaviours.
- **Rooms.** [Door](Assets/Scripts/Rooms/Door.cs) switches the active enemy group and sets the [camera](Assets/Scripts/Core/CameraController.cs) target. The camera eases into the next room. The last door of Level 1 loads Level 2.

## Run in Unity

1. Clone the repository and open its root folder in Unity Hub.
2. Use **Unity 6000.0.32f1**, the version recorded in [ProjectVersion.txt](ProjectSettings/ProjectVersion.txt). Wait for package import to finish.
3. Open [Assets/Levels/Level1.unity](Assets/Levels/Level1.unity) and press **Play**.

Start directly in Level 1. The menu scene is first in the build list but has no start action wired up. The final door in Level 2 still needs a 2D trigger and a destination.

## Project checks

Run `python3 checks/project.py` from the repository root to check scene order, room counts, prefab references and animation frames. These checks read Unity files without launching the editor. Use [the playtest checklist](docs/PLAYTEST.md) to verify runtime behaviour.

[Osama Aly](https://github.com/osama-aly-oa) · Unity 2D · C# · Unity Animator
