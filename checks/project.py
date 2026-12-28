"""Static checks against the serialized Unity project. Run with Python 3."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'Assets'


def read(path):
    return path.read_text(encoding='utf-8-sig')


def guid(path):
    return re.search(r'^guid: ([a-f0-9]{32})', read(path), re.M)[1]


class ProjectChecks(unittest.TestCase):
    def test_build_scenes(self):
        settings = read(ROOT / 'ProjectSettings/EditorBuildSettings.asset')
        scenes = re.findall(r'enabled: 1\s+path: (.+)\s+guid: (\w+)', settings)
        self.assertEqual([Path(p).stem for p, _ in scenes], ['_MainMenu', 'Level1', 'Level2'])
        for name, expected in scenes:
            self.assertTrue((ROOT / name).is_file())
            self.assertEqual(guid(ROOT / (name + '.meta')), expected)

    def test_rooms_and_transition(self):
        room = guid(ASSETS / 'Scripts/Rooms/Room.cs.meta')
        for number, count in [(1, 3), (2, 2)]:
            scene = read(ASSETS / f'Levels/Level{number}.unity')
            self.assertEqual(scene.count('guid: ' + room), count)
            if number == 1:
                self.assertIn('levelIndex: 2', scene)

    def test_prefab_references(self):
        prefabs = {guid(p): p.with_suffix('') for p in ASSETS.rglob('*.prefab.meta')}
        for path in (ASSETS / 'Levels').glob('Level*.unity'):
            refs = re.findall(r'm_SourcePrefab: .*?guid: (\w+)', read(path))
            self.assertIn(guid(ASSETS / 'Prefabs/Player/Player.prefab.meta'), refs)
            for ref in refs:
                self.assertTrue(prefabs[ref].is_file(), ref)

    def test_player_frames(self):
        sprites = {guid(p): p.with_suffix('') for p in (ASSETS / 'Sprites').rglob('*.png.meta')}
        for clip, count in [('Run', 8), ('Jump', 10), ('Attack', 4)]:
            source = read(ASSETS / f'Animation/Player/{clip}.anim')
            frames = re.findall(r'value: .*?guid: (\w+)', source)
            self.assertEqual(len(frames), count)
            for frame in frames:
                self.assertTrue(sprites[frame].is_file(), frame)


if __name__ == '__main__':
    unittest.main()
