---
name: minecraft-design
description: Design, critique, or rework Minecraft mod features, add-ons, data packs, and spin-off ideas so that they follow the game design philosophy of vanilla Minecraft. Use when the user pitches or plans a new block, item, mob, biome, structure, dimension, mechanic, boss, progression, or UI for Minecraft, asks if an idea "feels like Minecraft" or "feels vanilla", plans compatibility with other mods, wants a vanilla-style or "Vanilla+" mod, or asks why Mojang made a design choice, even if the user does not say "design". Do not use it for the code of a mod loader (Fabric, Forge, NeoForge) or for build, texture, or command questions without a design decision.
metadata:
  sources: "Jens Bergensten, Minecraft Game Design (Mojang internal booklet, first edition 2019); Minecraft Wiki, https://minecraft.wiki (Java Edition, checked December 2026)"
  version: "1.0"
---

# Minecraft design

This skill applies the guiding design principles of vanilla Minecraft to mod design. The rules are for the vanilla game, and the Minecraft team breaks them sometimes. The source also says that other projects must know why and when they break a rule. A good break gives value and is intentional. Thus, this skill does not forbid a feature. It makes each break of a rule visible and intentional.

## Workflow

Copy this checklist and mark each step:

- [ ] 1. Find the intent of the mod
- [ ] 2. Restate the feature as the player experiences it
- [ ] 3. Find the pillars that the feature serves
- [ ] 4. Check the feature against each principle
- [ ] 5. Give vanilla-style alternatives for each conflict
- [ ] 6. Write the design note

### 1. Find the intent of the mod

If the user states the intent, use it. If you cannot ask the user, assume that the mod must feel vanilla, and state the assumption in the design note. Otherwise, ask one question: "Must this feel like vanilla, or does it break vanilla on purpose?" Examples of purposeful breaks: a tech mod with machines, a skyblock pack, an RPG modpack, a minigame server. If the mod breaks vanilla on purpose, keep the check. Mark each conflict as an intentional break, not as an error, and write the reason in the design note.

### 2. Restate the feature as the player experiences it

Write three to five sentences from the view of the player: what the player sees, does, gets, and risks. Do not describe code, numbers, or config. This step exposes features that exist only in a menu, a tooltip, or a stat.

### 3. Find the pillars that the feature serves

Minecraft has ten pillars. A good feature serves at least one pillar and harms none. A feature harms a pillar when it removes what the player gets from it, for example a coordinate menu removes the curiosity of exploration. Name the pillars that the feature serves. If it serves none, tell the user, because the feature then has no clear reason to exist.

| Pillar | What the player gets |
|---|---|
| Exploration | Curiosity about what is behind the hill. The idea of no boundaries gives grandeur, also to players who stay near spawn. |
| Adventure | Something at stake and a reward to reap. Rewards unlock function that lets the player take on bigger challenges. The player invents personal quests. The ender dragon is the overarching goal. |
| Creativity | A small dirt house scales to castles and stadiums. Creativity also includes stories, role-play, art, and music, and sharing them with others. |
| Engineering | Gameplay from understanding how the game works (redstone, farms, spawn rules). The player outsmarts the game and "exploits" rules in clever ways. |
| Persistent | Each broken block leaves a permanent mark. Small drops feed the joy of hoarding. The journey is often more interesting than the destination. |
| Limitless | No end and no limits. Over-ambitious goals are never pointless. Nobody rules how players enjoy the game. |
| Scary | Tension from darkness, lava, cave-ins, sounds, and threats to the player's builds. Indifference is a worse enemy than creepers. |
| Simple | Blocky "ugly cute" art with personality. A low barrier for the community to make its own textures, models, and creatures. |
| Ridiculous | Silly things that made the team happy. The characters take their absurd world seriously, like Monty Python. |
| Multiverse | Each world is a separate reality. The core game stays unspecific and generic so that it fits all possibilities. |

### 4. Check the feature against each principle

Go through the principles below. For each principle that the feature touches, write one status: "follows" (no open problem), "conflicts", "at risk" (it depends on a detail that is not decided yet), or "intentional break". If the note of a row names a problem, the status is not "follows". Skip the principles that do not apply. Order the rows by severity: conflicts first, then at risk, then intentional breaks. Write a "follows" row only when the user could doubt it, because a long list of passes hides the conflicts. If the pitch has several features, write one note, and name the feature in each row. Use one row per principle, with the principle name as the skill writes it. Do not merge two principles in one row.

### 5. Give vanilla-style alternatives

For each conflict and each "at risk" row, give one alternative that keeps the goal of the feature and follows the principle. The principles decide. A precedent only shows one way to follow a principle. Not every vanilla feature follows the principles, so check each precedent against them before you cite it. Before you write the alternatives, read `references/precedents.md`. It lists vanilla precedents by design problem. Cite a precedent from the principles or from that file. If no precedent fits, name the pattern that the alternative copies, for example "an item that changes its look with a state, like the clock", and say that no direct precedent exists. Do not force a precedent that does not fit. If you state another vanilla fact, such as a precedent or how a mechanic works, and you are not sure of it, write "(unverified)" after it, because a wrong fact misleads the user. The pattern is often the same: replace a menu, a number, or a convenience with an object in the world that the player finds, crafts, or builds.

### 6. Write the design note

Use the template in the "Output template" section.

## Principles

### Interaction

- One block at a time. Each player action interacts with one block: break one block, pull one lever, till one block. One action can affect many blocks (a tree grows, TNT explodes, redstone runs), but it starts from one interaction. Reject copy-paste, building templates, area fill, and similar convenience tools. Why: an observer must understand what another player does, and must be able to help. Instant buildings break shared building.
- The players build the world. Villages do not grow by themselves and villagers do not build. If the village needs a wall, the players build it. The game offers a setting. The players decide what happens, when, and where. Reject mobs or systems that build structures for the player.
- Minecraft is not an editor. The game is breaking and placing blocks, finding treasure, hoarding items, and defeating the nightly monsters. Game rules, command blocks, and config pages must not take over the core of the game. Tools for map makers are acceptable when they serve players who make experiences for other players.
- You are not wearing a HUD. Show information through objects in the world, not text messages or a heads-up display. Avoid a dependence on the debug screen: players must not need coordinates, block states, or light levels. If such data matters to play, design an in-world tool for it.
- Call out effects, not numbers. A rule must have a clear and specific purpose. Show a difference as a new behavior, not as a hidden stat. The idea comes from Blood Bowl, where a Catcher has the same stats as a Lineman plus a "Catch" skill.

### Progression and balance

- Connect each new mechanic to the mechanics that exist. A feature that touches no other system feels bolted on. Ask: which existing blocks, items, mobs, or systems react to it, and which does it react to? Look at redstone, hoppers, farming, brewing, enchanting, trading, mob behavior, and world generation. Aim for links in both directions, so that players find combinations and the world feels alive.

- Not quite an RPG. The player character does not develop skills over time. Only the items carried and the player's knowledge define what a player can do. Experience levels are enchanting levels, a currency to improve equipment, not character levels. Reject skill trees, character stats, and class systems in a vanilla-style mod.
- New features respect existing ones. "Different" is more interesting than "better", for mechanics and for power. Do not add a new tier above netherite only to be stronger. Example: End cities and ocean monuments differ in mood and gameplay, not in power. If vanilla already does what the feature does, say so in the note and ask what the new feature adds. If it adds nothing different, reuse or extend the vanilla mechanic instead of a copy, because two features with one job crowd the game and confuse the player.
- Items must be multi-purpose. Inventories already hold hundreds of items. Give a new item more than one use, or a large gameplay impact (the totem of undying has one use but a large impact). Cheap second uses: a brewing ingredient, or a decoration block that players can craft.
- Protect the technology tree. Do not upset progression. Expand or deepen the technology tree instead. Charcoal gave light wherever there were trees, and that changed the early-game meta. Charcoal was acceptable because it solved a problem and allowed different play styles.
- Design the reward, then the challenge. The beacon came first, the wither came after. A challenge is easier to design than a reward, because a challenge has less impact on game balance.
- Assume that players automate. Players got the beacon pyramid from iron golem farms, not from grinding. Before you gate a reward behind a resource, ask how a farm can produce that resource.
- Give challenges with adequate rewards. Keep the player active with new challenges, and make each reward worth the challenge.
- Bugs are not features. Do not depend on undefined behavior. If players love a glitch, replace it with an intended feature.
- Prefer the readable option. The redstone repeater got delays of 1, 2, 3, and 4 ticks. Other sets covered more delays with fewer repeaters, but 1 to 4 was easier to understand.

### Danger and fairness

- Bad things happen, but by the player's fault. Disaster is common: lava, creepers. A player must be present to see it, and careful play must avoid it. The game must not create unavoidable situations. If it does, the impact must be small. If a mechanic can destroy hours of work, the player must start it and must be able to stop or prevent it.
  - The worst natural disaster is a (relatively tame) lightning strike.
  - Endermen take only natural, plentiful blocks such as dirt and stone.
  - Iron golems ignore creepers, because an attack would make a creeper destroy buildings with no player present.
- Death is real. Design for Hardcore difficulty. A mechanic must not depend on respawn. An achievement for a spectacular death was rejected, because in Hardcore it ends the run.
- Design for Peaceful difficulty too. Peaceful has no hostile mobs, and many players build there. A Peaceful player must be able to get a new block or item, or a replacement source, and the mechanic must still make sense without monsters. Vanilla precedent: animals stay friendly so that they work on Peaceful. If a reward needs a hostile mob, give a second source, such as trade, loot in a structure, or a craft.

### World and exploration

- Finding things is fun. Searching for them is not. In an infinite world, all things exist somewhere, but random walking is frustrating. Reward exploration without making it a necessity, and give a reasonable way to find each new structure or biome.
- Expand in all directions. Minecraft appeals to many player types. Keep features broad and let the community go deep into favorite topics.

### Creatures

- Real-life animals are friendly, or neutral at worst. This keeps the "ugly cute" style and keeps animals usable on Peaceful difficulty. Some animals defend themselves (wolves, polar bears). Real danger comes from the nocturnal monsters.
- Hostile mobs are unique. Build a new mythology. Do not use traditional fantasy beasts such as minotaurs and unicorns. The undead are a reference enemy that players compare other monsters with. The dragon is the main traditional exception.
- Mobs need personality. Visuals, sounds, and AI behavior make players relate to a creature. Start with eyes that look at nearby players. Add sound effects. Give each mob at least one behavior that makes it stand out: llamas spit, shulkers peek out, ocelots sneak up on chickens, wolves tilt their heads, pandas roll over.
- Human characters are human beings. Only players look like humans. Do not add human NPCs. Steve and Alex are placeholders for the player, not story characters. The exceptions are tutorial NPCs in Education Edition and Story Mode, where all characters are "players on a server".
- No blood, no gore. Cartoon violence is acceptable. Remove blood from animations, particles, and textures. The killer bunny and the zombie pigman textures lost their blood details.
- Gender neutrality is a core principle. Treat all creatures and monsters as genderless or of unknown gender. Avoid words such as "brethren", "king", or "duchess" in names, descriptions, and language files. Player characters can be "he" or "she", with equal ability and purpose.

### Lore and tone

- Expand the mysteries. Do not explain why there are monsters at night, what the illagers are, or who built the stronghold. Such questions start stories. If the designer has an answer, keep it secret. Do not write lore in tooltips, books, or dialog that closes a mystery.
- No item is truly unique. Do not add named weapons or unique characters, for example a crossbow called "Heartseeker". Named items connect worlds and make each world less special. This goes against the multiverse. A static story, such as a spin-off or an adventure map, can have named characters and items.
- Players make their own story. The player is a placeholder with a custom skin, not a named hero with a backstory.
- Allow some fun. Silly details are welcome (the frowny face of the observer). The characters take them seriously.
- Keep the look simple. Use blocky models and low-resolution textures, and find personality in small details: crossed eyes of pigs, bushy brows of illagers.

### Performance and compatibility

These two principles do not come from the source. They cover the conditions of a mod: it runs on the hardware of many players, and next to other mods.

- Design for low cost. Most players must be able to run the mod, also on modest hardware, and the costs of all installed mods add up. Prefer a design that reacts to an event (a block placed, a crop grown, a player action) over one that checks every tick. Limit each radius, the number of entities, and the number of blocks that update over time. Flag a design whose cost grows with the size of the world or with the number of placed blocks, for example a block that scans a 9x9 area every minute.
- Integrate with the mods that players install next to it. Players rarely run one mod alone. Make the new blocks and items reachable through shared tags (data labels that group blocks or items), not fixed lists, so that other mods can use them and they can use other mods. Also design ready, optional integrations with popular community mods where the link makes sense, for example a new crop in the recipes of a cooking mod, or a new ore in the processing of a tech mod. Each integration loads only when the other mod is present, and the mod works alone. Add an integration only when it makes sense in both mods, not to raise a count. If you are not sure that a mod exists or how it works, write "(unverified)" after its name.

## Output template

Omit a section that has no content, for example Assumptions when the user stated the intent, or Changes when nothing conflicts. Do not write "None".

```markdown
# <Feature name>

## Assumptions
<The intent of the mod and other assumptions.>

## Player view
<Three to five sentences from step 2.>

## Pillars served
<Pillar>: <one sentence on how the feature serves it.>

## Principle check
| Principle | Status | Note |
|---|---|---|
| <name> | follows / conflicts / at risk / intentional break | <feature>: <one sentence> |

## Changes
1. <Conflict> -> <vanilla-style alternative> (precedent: <vanilla example>)

## Mod integrations
| Mod | What the integration does | Why it makes sense |
|---|---|---|
| <mod name> | <one sentence> | <one sentence> |

## Intentional breaks
<Each break with the reason and the value it gives.>

## Open questions
<Questions for the user, for example the source of a reward or the farm risk.>
```

## Gotchas

- "Vanilla does it" does not justify a feature. Vanilla also breaks the principles, for example the debug screen shows coordinates. If the user defends a design with a vanilla feature that conflicts with a principle, keep the conflict in the check and say that the vanilla feature has the same problem.

- The source puts mods outside its scope. Do not tell the user that a mod "violates" Minecraft. Say that the feature differs from vanilla, and ask if the difference is intentional.
- Experience levels are not RPG levels. Do not use XP as proof that Minecraft has character progression.
- A mod config screen, a command, or a keybind that shows data is HUD and editor territory. Ask for an in-world item or block first.
- A mob that targets player builds on its own (a block-breaking raid, a griefing mob) conflicts with fairness, also if it is hostile only at night. Limit it to natural, plentiful blocks, or make the player start the event.
- A new mob that looks human conflicts with "human characters are human beings". Use a villager-like or illager-like design. Illagers suit plots that need a villain, and their skills must be closer to magic than engineering.
- A stronger tier is the easiest feature to add and the most likely to break balance. Look for a sideways option first: a different effect, a different environment, a different use.
- Players will find the cheapest farm for any resource. Check the reward and the challenge against a farm, not against manual play.
- A "fun bug" in the mod is a debt. Turn it into a documented feature, or remove it.
