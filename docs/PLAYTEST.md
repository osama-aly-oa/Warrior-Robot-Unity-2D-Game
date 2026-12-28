# Warrior Robot playtest

Start in Level 1 with Unity 6000.0.32f1. Leave each box unchecked until you have observed the result in Play Mode.

- [ ] Walk both ways and compare a short Space tap with a held jump.
- [ ] Jump just after stepping off a ledge. Repeat after waiting longer than 0.25 seconds.
- [ ] Hold the left mouse button while stationary. Check that running or jumping prevents new shots.
- [ ] Hit an enemy, take damage and collect health. Check the health display.
- [ ] Cross a room doorway in each direction. Check camera movement and enemy activation.
- [ ] Pause and resume with Escape. Verify time resumes after restarting from pause.
- [ ] Reach the Level 1 exit and verify Level 2 loads.
- [ ] Check the Console for missing scripts and null references in each scene.

## Scene wiring to verify before a standalone build

- The first build scene, `_MainMenu`, has no game start script attached. The F-key scene loader is attached in Level 1.
- The final door in Level 2 has a 3D BoxCollider. The door script expects a 2D trigger, and no next room or level is assigned.
- Level 2 has no instance of the Level 1 pause controller in the scene file. Check pause and game-over handling separately.
