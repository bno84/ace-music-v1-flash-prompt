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

Invoke `$ace-music-v1-flash-prompt` in Codex or
`/ace-music-v1-flash-prompt` in Claude Code with a request like this one.

> Write an ACE Music V1 Flash caption for an instrumental soul track.
> Start with a dry drum break, bring in a baritone sax, then let the organ
> take over the hook.

## Browse the examples

The skill can search 200 bundled SongBench prompts using Python 3 and the
standard library. Search results list IDs and styles. Open an ID to read
the caption and lyrics.

```sh
python3 scripts/examples.py --language en country
python3 scripts/examples.py --show 001
```

## Sources and license

bno84 adapted ACE Music’s [prompting guide](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/f2a5da7254dd8721c67af88935448150e75cb853/docs/PROMPTING.md),
[cover guide](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/f2a5da7254dd8721c67af88935448150e75cb853/docs/COVER.md) and [formatter](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/f2a5da7254dd8721c67af88935448150e75cb853/acemusic/lm/contract.py#L48-L72).
The skill and helper use [Apache-2.0](LICENSE).
The [examples](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/f2a5da7254dd8721c67af88935448150e75cb853/acemusic/data/examples.json) are unchanged.
[Upstream](https://github.com/ACE-Music/ACE-Music-V1-Flash/tree/f2a5da7254dd8721c67af88935448150e75cb853#license) lists no separate license for the lyrics.
