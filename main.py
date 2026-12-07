"""LOCK-3 — Best AI Video Formula for Animation (make.fun entry).

Writes the formula to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
a compact, repeatable recipe for AI animation video that locks one
character, one sound and one look across every scene, applied scene by
scene to "Milo the Orange Cat and the Rain Lantern". Stdlib only,
deterministic, no network, no clock, no randomness.
"""

import os

ENTRY = (
    "LOCK-3: same character, sound, look, every scene.\n"
    "TEMPLATE: \"Pixar 3D, [CHARACTER], [ACTION], [SETTING], seed 424242, "
    "ref milo_ref.png, 9:16, 24fps.\"\n"
    "WORKFLOW: 1 Sheet+voice. 2 Storyboard. 3 Gen S1+lock. 4 Copy prompt "
    "verbatim; change only ACTION/SETTING. 5 Upscale, mix, grade.\n"
    "TOOLS: Kling/Runway video, ElevenLabs voice, CapCut edit, Suno music.\n"
    "CHARACTER: Milo: small orange tabby, big green eyes, blue knitted "
    "scarf. Same sheet+seed 424242+ref in EVERY prompt; reject off-model "
    "frames.\n"
    "SOUND: One voice/character: Milo warm young male, +2 pitch, 0.95x. "
    "Rain -18dB. Piano 60bpm, same track, -12dB under speech.\n"
    "QUALITY: 9:16, 24fps, Pixar 3D, warm light, motion 0.35, slow "
    "push-in only, no cuts, one LUT.\n"
    "SCENES (Milo+Rain Lantern): 1 Milo walks in rain, lantern unlit. "
    "2 Lantern glows gold, rain turns to sparkles, piano in. 3 Milo shares "
    "the light under one umbrella, same voices+piano.\n"
    "CARRY: End on a still of Milo+lantern; next scene starts from it, "
    "same seed+ref."
)

MAX_CHARS = 1000


def validate_entry(entry: str) -> None:
    """Guard the competition gate: 1-1000 chars, not only white space."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only white space")


def write_entry(entry: str, out_dir: str | None = None) -> str:
    """Write the entry exactly, no trailing newline; return the path."""
    out_dir = out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    return target


def main() -> None:
    validate_entry(ENTRY)
    target = write_entry(ENTRY)
    # Self-verify: read the file back and confirm it is exactly the entry.
    with open(target, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("written entry.txt differs from ENTRY")
    print(f"wrote {target}: {len(written)} chars, gate 1-1000: OK")


if __name__ == "__main__":
    main()
