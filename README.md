# Pokémon BW QoL APworld Plugin
An optional APworld that adds some QoL features to the main BW APworld

The latest version of this plugin (v2.0.x) is comptabile with v0.4.10+ of the main BW APworld.

## Features
### ROM Changes
- Check out the [ROM Changes](https://github.com/Radis7Noir/pokemon_bw_qol_plugin/blob/main/ROM%20Changes.md) page to see the list of changes.

### Options
- Check out the [YAML Template](https://github.com/Radis7Noir/pokemon_bw_qol_plugin/blob/main/Pokemon%20Black%20and%20White.yaml#L955) file to see the options and their descriptions.

## Installation
- Download the latest release of the plugin APworld
- Place it in the `custom_worlds` folder of the Archipelago folder
- Restart the AP launcher
- Add the following options to the Black and White YAML under `plugin_options` or use the provided template:
```
  plugin_options:
    qol:
      auto_run: false
      battle_scene: 'on'
      battle_style: switch
      better_marts: false
      bike_everywhere: false
      blind_trainers: false
      fast_hatch: false
      guaranteed_catch: false
      guaranteed_escape: false
      guaranteed_fishing: false
      gym_warps: false
      hm_use: vanilla
      instant_text: false
      pokemon_entrance_animations: vanilla
      remove_phenomenon_items: false
      remove_pickup_animation: false
      remove_surf_bike_music: false
      skip_intro: false
      skip_intro_gender: {male: 50, female: 50}
```
- Change the above options as seen fit and generate the seed as usual
  - When running the .apwhite/.apblack/.apbw patch, the produced .nds file should include the features that have been activated.

## Credits
### Contributors
- Slimey for creating the BW apworld, the plugin system and helping me with the code. They also made the `pokemon_entrance_animations` option and adapted the Skip Intro tutorial made by Delta (Mi460) as well as the Instant Text code
- The PokéTracker Pals team for testing and giving suggestions
  - Pain_Seer
  - palex00
  - Seafo

### Tools and Resources
- The Kingdom of DS Hacking Discord server for various tutorials and offsets
- Multiple AR codes from unknwon contibutors
- FrostsGen5Editor (FrostFalcon)
- CTRMap & CTRMapV (HelloOO7)
- HxD

## AI Usage Disclosure
This project does not contain AI generated art or assets. Claude (an LLM) was used at the start of the project to:
 - Explain code
 - Debug code
 - Fix code

This should not represent more than 5% of the work done for the entire project and it is no longer used since v2.0.0. Everything was reviewed and tested manually.
