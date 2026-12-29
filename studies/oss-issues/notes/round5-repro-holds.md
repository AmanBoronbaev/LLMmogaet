# Round 5: verified technical findings withheld

## C-018 image-rs/image

0.25.10 and exact HEAD 4da0cb2d131d0497809edd8aab857403cae86aca both executed. Public huerotate(Rgb([17u8,153,241]),360) gives [16,153,240] while 0 gives exact [17,153,241]. Documentation [describes a full turn as no-op](https://github.com/image-rs/image/blob/4da0cb2d131d0497809edd8aab857403cae86aca/src/imageops/colorops.rs#L215-L219). Search for huerotate/360/rounding/hue rotation in all issue/PR states found no exact RGB8 match; unrelated RGB16 issue #2860 already has PR. [Organization LLM policy](https://github.com/image-rs/organization/blob/main/CONTRIBUTING.md#llm-policy) requires human-written issue/PR comments and PR descriptions; hold because agent should not produce the community communication. No upstream issue.

## C-019 meshio binary PLY

meshio 5.3.5, actual untouched default SHA b2ee99842e119901349fdeee06b5bf61e01f450a (same release), CPython3.12.16/Numpy2.6.0/Trimesh5.2.6. Valid triangular mesh exported from Trimesh with integer face label 7 and binary_little_endian, include_attributes=True; meshio.read raises TypeError object of type numpy.int32 has no len(). Same mesh with label exported ASCII correctly reads cell data; binary without labels reads geometry; both little and big-endian faces independently verified. [Meshio source](https://github.com/nschloe/meshio/blob/b2ee99842e119901349fdeee06b5bf61e01f450a/src/meshio/ply/_ply.py#L316-L331), [PLY primary spec](https://gamma-web.iacs.umd.edu/POWERPLANT/papers/ply.pdf). #1402 different IndexError, #889 different custom lamp element. However activity gate failed: default branch last commit Jan 2024; [maintainer responded to maintenance status inquiry](https://github.com/nschloe/meshio/issues/1558#issuecomment-4370259544) May 2026 that spare maintenance time is limited, no merged PR in 2026 found. Technically real finding is withheld rather than increasing an apparently inactive project's backlog. No external submission.

## Pygments controls

The JavaScript template-literal nested braces and BigInt numeric separators failed on 2.21.1 but both passed on actual current checkout 20a546bcd3567d637bac057203fc156a9e5823a6. [Pygments AI policy](https://github.com/pygments/pygments/blob/master/AGENTS.md) also forbids autonomous issue submissions. No report.
