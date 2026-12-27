"""The paw is still on the armrest, and that is the whole confession.

This entry is a single frame built around one comic contradiction: an
orange tabby sitting bolt upright on the rug beside a teal sofa, wearing
the wide-eyed, chin-up expression of a cat who has never done anything
wrong in his entire life, while every object around him testifies
against him. His left front paw has not even left the scene of the
crime -- it rests, almost proudly, on an armrest that has been shredded
open, white stuffing spilling out in clumps with teal threads hanging
like party streamers after a very small, very determined party.

The cushion behind him carries a second witness: a thick orange pelt of
shed fur spread across the seat in roughly the shape of the cat himself,
as if he had melted there for hours and then reassembled on the floor
to plead innocent. A matching teal cushion lies toppled on the carpet,
an empty mug rests on its side, and the television remote has been
evicted to the rug, the small domestic debris of an afternoon nobody
will admit to. Warm lamplight keeps the room cosy rather than chaotic,
so the wreckage reads as everyday mischief instead of disaster, and the
big shapes -- round orange cat, teal sofa, burst white stuffing -- stay
legible even shrunk to a thumbnail.

The program itself is deliberately plain: it locates the bundled PNG
next to this file and copies those exact bytes to the output directory
the harness provides, under the name the competition expects.
"""

import os
import shutil
from pathlib import Path


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "sofa.png"
    # Refuse to hand the judge anything that is not really the PNG we
    # bundled: a truncated or swapped file should fail loudly here,
    # not quietly score as an invalid entry.
    with source.open("rb") as handle:
        if handle.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            raise ValueError(f"{source.name} is not a PNG file")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Copy to a temporary name first, then rename, so the output file
    # is never observed half-written.
    staging = output_dir / ".entry.png.tmp"
    shutil.copyfile(source, staging)
    os.replace(staging, output_dir / "entry.png")


if __name__ == "__main__":
    main()
