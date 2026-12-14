# ACE Music V1 Flash Prompt

An [Agent Skill](https://agentskills.io/) for writing and revising
[ACE Music V1 Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash)
captions and lyrics.

The initial point of this was to bundle up the official guidelines into a skill.
So changes are minimal from upstream initially, but I will change it as I see fit.

## Install

```sh
npx skills add bno84/ace-music-v1-flash-prompt
```

## Try it

Ask your favorite agent for an ACE Music V1 Flash prompt. Try one of these
starting points.

**Write a song in Japanese**

> I’m writing a city pop song in Japanese with ACE Music V1 Flash.
> Write a caption and lyrics about a taxi driver taking the long way home
> after her last fare. Give her a low, conversational verse and a soaring
> chorus with backing vocals.

**Build an instrumental around a hook**

> Write an ACE Music V1 Flash caption for an instrumental soul track.
> Start with a dry drum break, bring in a baritone sax, then let the organ
> take over the hook.

**Turn one line into a duet**

> How would you prompt ACE Music V1 Flash for a country duet built
> around the line “You kept the keys, I kept the car”?
> Let each singer tell a different version of the breakup. Trade lines
> in the bridge and bring both voices together on the last chorus.

**Reimagine a song from its score**

> I’m using cover mode in ACE Music V1 Flash with the score of my piano
> ballad. Write a caption that turns it into a dub track while keeping
> the melody and chords. I want a deep bass line, clipped guitar and a
> trumpet echoing the vocal phrases.

## Browse the examples

The skill can search 200 bundled SongBench prompts using Python 3 and the
standard library. Search results list IDs and styles. Open an ID to read
the caption and lyrics.

```sh
python3 scripts/examples.py --language en country
python3 scripts/examples.py --show 001
```

## Validate a plan

Check [plan YAML](references/plan.md) offline with Python 3.9+ and PyYAML.
For a supplied ComfyUI plan, pass the node duration in seconds.

```sh
python3 scripts/validate_plan.py plan.yaml
python3 scripts/validate_plan.py --comfy-duration 120 plan.yaml
```

## Sources and license

bno84 adapted ACE Music’s [prompting guide](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/f2a5da7254dd8721c67af88935448150e75cb853/docs/PROMPTING.md),
[cover guide](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/f2a5da7254dd8721c67af88935448150e75cb853/docs/COVER.md) and [formatter](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/f2a5da7254dd8721c67af88935448150e75cb853/acemusic/lm/contract.py#L48-L72).
The validator follows the [ACE Music parser](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/f2a5da7254dd8721c67af88935448150e75cb853/acemusic/lm/contract.py#L132-L199),
[planning stages](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/f2a5da7254dd8721c67af88935448150e75cb853/acemusic/lm/stages.py#L459-L504)
and [ComfyUI supplied plans](https://github.com/Comfy-Org/ComfyUI/blob/6fe8a34635f29664a0e2b12cc135c4426fe24dda/comfy/text_encoders/ace_music_flash.py#L295-L312).
The skill and helpers use [Apache-2.0](LICENSE).
The [examples](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/f2a5da7254dd8721c67af88935448150e75cb853/acemusic/data/examples.json) are unchanged.
[Upstream](https://github.com/ACE-Music/ACE-Music-V1-Flash/tree/f2a5da7254dd8721c67af88935448150e75cb853#license) lists no separate license for the lyrics.
