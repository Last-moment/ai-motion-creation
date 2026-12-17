# Cyaegha · USAO

[简体中文](README.md)

**[Source and AE timelines](../../downloads/cyaegha/Cyaegha-Source.zip?raw=true)** · [Checksums](../../downloads/cyaegha/SHA256SUMS.txt) · [Cyaegha skill](../../skills/cyaegha-pv/SKILL.md)

The three Blender files are separate downloads. Select a scene in the table below, or rebuild all three using the scripts in the ZIP.

A recovered production archive for a fan-made music video of USAO’s Cyaegha from Arcaea. The original working files were removed. This edition combines recovered production code, three Blender scenes rebuilt from scripts, and new After Effects timelines based on the recorded edit. The original AEP, hand-saved Blender files, music, character artwork, Live2D assets, rendered video and caches are excluded.

## Open a scene or timeline

| File | What to inspect |
| --- | --- |
| [Folium.blend](blender/art/Folium.blend?raw=true) | Garden corridor, 196 mesh objects and 10 cameras. Check frames 373 and 625. |
| [Gate.blend](blender/art/court/Gate.blend?raw=true) | Architectural depth and a camera handoff at frame 145. |
| [Arcades.blend](blender/art/loom/Arcades.blend?raw=true) | Three spaces starting at frames 1, 193 and 481. |
| [Cyaegha_Cut.jsx](timeline/Cyaegha_Cut.jsx) | Rebuild 39 continuous shot layers. Open an AE project and choose File → Scripts → Run Script File. Optionally select a full-length local video. |
| [Cyaegha_AE_Markers.jsx](timeline/Cyaegha_AE_Markers.jsx) | With a 60 fps composition active, add 36 sections, 216 cues and optional tracks for 113 bars and 449 beats. |
| [Cyaegha_Study.jsx](timeline/Cyaegha_Study.jsx) | A separate study of 12 graphic transitions with 13 accent markers. |

The [edit list](timeline/cuts.csv) uses zero-based, end-exclusive ranges at both 60 and 120 fps. The 8,537 edit frames map to 17,074 delivery frames. The [opening detail sheet](timeline/opening_R03.json) describes an earlier, finer-grained 28-shot breakdown of the opening.

## Verification and limits

All three Blender scenes were reopened in Blender 5.2. They preserve geometry and keyed cameras. Shading and final compositing used external passes. The JSX scripts passed syntax and simulated execution tests. They have not been run in a live AE session. The [production modules](Rush/README.md) come from different stages of the edit and lack some dependencies. They cannot reproduce the entire film on their own.

Supply your own authorized media. All rights in the music, characters and third-party works remain with their respective owners.
