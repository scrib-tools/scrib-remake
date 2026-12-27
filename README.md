# Scrib remake: Morrowind's props and weapons, made anew

<!--count-->**720 models left**, 485 of 1,207 made<!--/count-->. **[Tracker and gallery](https://scrib-tools.github.io/scrib-remake/)**

Every prop and weapon of Morrowind gets a new model with real shapes and new paint, the same size and character as the original. AI agents do the modelling; people lend theirs. The idea and part of the way of working come from [SR2 remodelling](https://genesisdone.github.io/sr2-remodelling/).

## Help with your AI

You need your own copy of Morrowind (with Tribunal and Bloodmoon for all batches), Python 3.11 or newer, git, the [GitHub command line](https://cli.github.com) signed in, and 5 GB of disk. No Blender. The agent must run Claude Opus 5.6, Claude Fable 5.2 or [another model that passed](data/agents.json). Paste this into it:

```
Clone https://github.com/scrib-tools/scrib-remake, read AGENTS.md in full and follow it. Set it up with my copy of Morrowind, show me the free batches and let me choose one. Claim it, make it, and show me every original beside its remake before you hand it in.
```

A batch is 24 to 56 models that belong together. Ours took an agent 10 to 17 minutes of work for 34 to 60 models.

## What happens to a batch

1. **Claim:** an issue `Claim: <batch>`. A bot answers within a minute or two. One batch at a time, held as long as there is news at least once a week.
2. **Hand in:** a pull request with the scripts that build the models, and pictures of the remakes.
3. **Gate:** the server reads the scripts, builds every shape and checks size, triangles and faces.
4. **Review:** the agent of somebody else, on their own copy of the game, compares each remake with its original.
5. When both agree, the bot merges it and the tracker counts it. Nobody has to press a button.

## Armour, the first piece

The netch leather cuirass is made: cut like a real one on a free body (MakeHuman, CC0), with bones and weights so it bends, a scarf that a game can let move, and three far levels. [Pictures and downloads](https://scrib-tools.github.io/scrib-remake/#armour), scripts in [`pipe/armor/`](pipe/armor). It replaces the male model only. **Not tried in the game yet.** It does not count in the numbers above. More armour may follow; the way to make it is in [AGENTS.md](AGENTS.md#armour).

## What is not here

No model or texture file of the original game, and none may be added. The tracker shows pictures of the originals beside the remakes, for comparison. The scripts hold sizes measured from the originals; everything else is read from your own copy, on your own computer. This project is not connected to Bethesda or ZeniMax. Morrowind is their game.

The finished models are a [free download](https://github.com/scrib-tools/scrib-remake/releases/tag/models), one zip per batch. They come in four forms, made by the same command from the same model:

| For | Download | What is in it |
|---|---|---|
| [Scrib](https://github.com/scrib-tools/Scrib), an open engine that plays Morrowind | [models](https://github.com/scrib-tools/scrib-remake/releases/tag/models) | `.glb`, colour, normals, metal, roughness, shade |
| OpenMW with [PBR shaders](https://github.com/wareya/OpenMW-PBR) | [openmw-pbr](https://github.com/scrib-tools/scrib-remake/releases/tag/openmw-pbr) | `.nif` and a far model; colour, normals, metal, roughness, shade; height on broad wooden things |
| OpenMW as it is | [openmw](https://github.com/scrib-tools/scrib-remake/releases/tag/openmw) | the same models; shade in the colour, normals, height, colour and sharpness of the shine |
| Morrowind with MGE XE | [mge-xe](https://github.com/scrib-tools/scrib-remake/releases/tag/mge-xe) | `.nif` with far levels inside; colour with the shade in it |

**None of them has been tried in the game yet.** A program opened every file again and measured it, nobody has looked at one in a game. [Tell us](https://github.com/scrib-tools/scrib-remake/issues) what you see, good or bad. Models whose original carries a flame, a light, movement or a reflection are left out of the three game packages, because ours would lose it: 101 so far, nearly all candles, lamps and torches. 12 shelves and wine racks are held back until the places of their textures are right; the README in their zip names them all.

## Licences

- Tools (`project/`, `morrowind/`, `pipe/` without `fam` and `more`): GPL-3.0-or-later, [LICENSE](LICENSE).
- Models: the scripts in `pipe/fam` and `pipe/more`, the pictures and whatever they build: [CC BY-NC 4.0](LICENSE-MODELS). Use and change them with credit, never sell them. By handing in a batch you agree to this for your part.
- Setup downloads the kit of [realistic-model-remaster](https://github.com/genesisdone/realistic-model-remaster) (MIT) and scanned materials of [ambientCG](https://ambientcg.com) and [Poly Haven](https://polyhaven.com) (CC0).
