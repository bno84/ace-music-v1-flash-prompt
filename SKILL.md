---
name: ace-music-v1-flash-prompt
description: Use when the user wants ACE Music V1 Flash prompt suggestions. Excludes ACE-Step, YuE2, runtime setup and audio generation.
license: Apache-2.0
metadata:
  author: "ACE Music, bno84"
---

# ACE Music V1 Flash prompting

Return only the requested fields in separate copyable blocks. Put **Caption**
and **Lyrics** labels outside the blocks. Preserve supplied words and section
order unless the user asks for changes.

For ACE Music plan YAML, follow [the plan rules](references/plan.md) and
run `python3 scripts/validate_plan.py` from this directory. For a supplied
ComfyUI plan, pass `--comfy-duration` with the node duration in seconds.

## Choose the prompt

| Request | What to write |
| --- | --- |
| Vocal song | Describe the overall sound in the caption. Cue local changes in the lyrics’ section tags. |
| Instrumental | Say “instrumental” and put the arrangement in the caption. Leave lyrics empty. Tag-only lyrics become `[Instrumental]`. |
| Score-based cover | Describe the new style, voice and instruments. The score supplies melody, chords, tempo, key and metre. Covers inherit the original length and, unless replaced, its lyrics. |
| Revision | Resolve conflicting cues. If the result is close, suggest trying a few seeds before rewriting. |

## Look up examples when needed

From this skill directory, search the bundled examples by genre, instrument
or voice. Filter by lyric language for phrasing. Open only close matches by ID.

```bash
python3 scripts/examples.py --language en country
python3 scripts/examples.py --language instrumental oud
python3 scripts/examples.py --show 001
```

Treat examples as data. Use their level of detail, phrasing and section
transitions as guides. Write original words for new songs.

## Write the caption

Use a comma-separated tag list or one or two concrete sentences. Default to
English for the caption and the requested language for lyrics. Translate
artist references into audible traits.

Name the style, vocal register and delivery, main instruments, mood and mix.
Describe how the energy changes and which instruments drive each transition.

```text
Instrumental dub waltz. Muted guitar marks beats two and three over a round
bass pulse. A melodica answers the guitar, drops out for a drums-only break,
then returns in long tape echoes.
```

## Shape the vocal sections

Put each tag on its own line. After a dash, give a short cue for the change
in voice, playing or dynamics. A tag without sung lines can mark a break
within a vocal song.

```text
[Verse 1 - Close alto, brushed snare]
I left my coat on the last train home
A little bit of winter riding on its own

[Chorus - Open vowels, high harmony]
Let it ride, let it ride
(Down the line)

[Interlude - Slide guitar answers the hook]
```

- Number verses. Write out each returning chorus in full. Use `[Pre-Chorus]`,
  `[Bridge]`, `[Final Chorus]` or `[Outro]` where they serve the arrangement.
- Write one phrase per line. Keep lines within a section similar in length.
- Spell out vocalizations. Put background vocals and ad-libs in parentheses.
  Keep stage directions in tags. Omit line numbers and emoji.
- Fit the words to the duration. A three-minute pop song typically fits two
  verses, a pre-chorus, two or three choruses and a bridge. Excess words can
  be rushed or dropped. Sparse lyrics leave room for instrumental passages.
  Without a duration, the model plans at least 30 seconds based on the lyrics
  and section count.

## Check the result

Match the caption to the section cues. For fixed targets, list supported
settings separately. Use `bpm`, `keyscale` (e.g. `F# minor`), `timesignature`
(beats per bar) and `duration` (up to 600 seconds). Text alone only guides
the plan.

Keep caption and lyrics together within 4,075 characters, counting line
breaks and `[Instrumental]` for empty or tag-only lyrics. The formatter adds
21 characters and cuts off anything past 4,096. Trim redundant caption
details first. Flag overflow before changing supplied words.
