"""Build browser story data from the original Python manuscript, preserving duplicate scenes."""
from pathlib import Path
import ast
import json
from collections import deque

ROOT = Path(__file__).resolve().parents[1]
source = ast.parse((ROOT / "story_content.py").read_text())
entries = next(n.value for n in ast.walk(source) if isinstance(n, ast.Return))
story = {}
for key, value in zip(entries.keys, entries.values):
    ident = ast.literal_eval(key)
    if ident in story:
        # Preserve the second version instead of silently overriding the first.
        ident += "_alternate"
    story[ident] = ast.literal_eval(value)

def choice(node, label, target):
    story[node]["choices"].append((label, target))

# Recover existing orphaned chapters with contextual choices.
choice("4AAA", "Explore the stairway behind the wall.", "hidden_stairs")
story["hidden_stairs"] = dict(text="Beyond the loose brick, a narrow stairway sinks into the dark. A drawer beside it holds the edge of an old letter.", choices=[("Descend into the room below.", "6AAG"), ("Stay here and search the drawer.", "6AAH")], image="images/image4AAA.jpeg")
choice("2AB", "Read the diary for clues about the Shadow.", "3AB17")
choice("3AB6", "Search the wall cavity for another artefact.", "3AB16")
choice("3AB6", "Explore the rest of the house.", "3AB21")
choice("3AB8", "Study the spell before trying it.", "3AB10")
choice("3AB10", "Search for another way to confront the Shadow.", "3AB21_alternate")
choice("3AB14", "Examine the room before leaving.", "3AB18")
choice("3AB9", "Trace the protective circle, then step outside it.", "3AB19")
choice("3AB17", "Try a little humour to disarm the Shadow.", "3AB20")
choice("3AB17", "Reflect on the sorcerer's life.", "3AB20_alternate")
choice("3AB3", "Ignore the mirror's warning.", "End_Bad_3")
story["3AB1"]["choices"] = [(label, "3AB4" if target == "3AB5" else target) for label,target in story["3AB1"]["choices"]]
# Use existing, related illustrations where an exact scene image was never committed.
fallbacks = {"6AAG":"image3AB6.jpeg","6AAH":"image3AB8.jpeg","3AB7":"image3AB4.jpeg","3AB10":"image3AB8.jpeg","3AB16":"image4AAA.jpeg","3AB17":"image3AB8.jpeg","3AB18":"image3AB6.jpeg","3AB19":"image3AB9.jpeg","3AB23":"image3AB14.jpeg","End_Bad_3":"image_end_bad_2.jpeg","End_Bad_4":"image3AB5.jpeg"}
for ident, node in story.items():
    if not (ROOT / node["image"]).is_file():
        node["image"] = "images/" + fallbacks[ident]
        node["illustrationReused"] = True
# A handful of original choices went to the same destination; keep both.
visited = set()
queue = deque(["0"])
while queue:
    n = queue.popleft()
    if n in visited: continue
    visited.add(n)
    queue.extend(dst for _, dst in story[n]["choices"])
assert visited == set(story), set(story) - visited
assert all((ROOT / n["image"]).is_file() for n in story.values())
ends = [k for k,v in story.items() if not v["choices"]]
print(f"{len(story)} reachable scenes; {len(ends)} endings")
(ROOT / "story-data.js").write_text("window.STORY = " + json.dumps(story, ensure_ascii=False, separators=(",",":")) + ";\n")
