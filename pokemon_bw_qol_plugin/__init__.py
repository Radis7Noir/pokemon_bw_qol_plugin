# Do not change anything about the imports unless you know what you do
import pkgutil
from typing import TYPE_CHECKING
if __name__ == '__main__':
    from data.api import PluginProtocol
else:
    from .data.api import PluginProtocol
try:
    if TYPE_CHECKING:
        from worlds.pokemon_bw.ndspy.rom import NintendoDSRom
        from worlds.pokemon_bw.rom import PokemonBWPatch
        from worlds.pokemon_bw.items import PokemonBWItem
        from worlds.pokemon_bw.data import SpeciesData, ExtendedRule
        from worlds.pokemon_bw import PokemonBWWorld
    from worlds.pokemon_bw.plugins._dev import DEV
except ImportError:
    DEV = False


def resolve_bool(value: bool | int | str) -> bool:
    if isinstance(value, str):
        value = value.strip().casefold()  # remove whitespace and make all letters lowercase
        if value == "true":
            return True
        elif value == "false":
            return False
        else:
            return False
    return bool(value)


# This has to exactly be named "Plugin" and should inherit from "PluginProtocol"
class Plugin(PluginProtocol):

    name = "Pokemon BW QoL Plugin"
    domain = "qol"
    version = "2.1.0"
    author = "RadisNoir"

    def patch(self):
        from worlds.pokemon_bw.patch.script_editing import disassemble, assemble, Line
        from worlds.pokemon_bw.data.version import version


        # Version Check
        if not (0, 4, 12) <= version < (0, 5, 0):
            raise Exception("Version mismatch detected. The installed QoL plugin is only compatible with v0.4.x of the main BW apworld, starting with v0.4.12. Please update or delete the plugin apworld in the custom_worlds folder.")

        option_or_setting = self.get_option if self.domain in self.all_plugin_options else self.get_setting

        # Auto-run
        if resolve_bool(option_or_setting("auto_run", False)):
            ov_21 = self.get_overlay(21)
            ov_21[0x1cee5] = 0xd1  # grid
            ov_21[0x1dff1] = 0xd1  # rail


        # Battle Scene
        match option_or_setting("battle_scene", "on"):
            case "on":
                pass
            case "off":
                arm9 = self.get_arm9()
                arm9[0x0434e] = 0x0a


        # Battle Style
        match option_or_setting("battle_style", "shift"):
            case "shift":
                pass
            case "set":
                arm9 = self.get_arm9()
                arm9[0x04346] = 0x0a


        # Better Marts
        if resolve_bool(option_or_setting("better_marts", False)):
            for i in [3, 13, 25, 46, 70, 104, 114, 120, 127, 437, 446, 452, 467]:
                loaded_file = pkgutil.get_data(__name__, f"files/a003/{i:03d}")
                narc_file = self.get_from_narc("a/0/0/3", i)
                self.otpp_patch_array(narc_file, loaded_file)
            for i in [2, 16, 40, 82, 130, 198, 218, 230, 244, 796, 814, 826, 850]:
                loaded_file = pkgutil.get_data(__name__, f"files/a057/{i:03d}")
                narc_file = self.get_from_narc("a/0/5/7", i)
                self.otpp_patch_array(narc_file, loaded_file)


        # Bike Everywhere / Remove Surf & Bike Music
        bike_everywhere = resolve_bool(option_or_setting("bike_everywhere", False))
        remove_surf_bike_music = resolve_bool(option_or_setting("remove_surf_bike_music", False))
        if bike_everywhere or remove_surf_bike_music:
                    map_headers = self.get_from_narc("a/0/1/2", 0)
                    MAP_HEADER_SIZE = 48
                    FLAGS_OFFSET = 31  # 0x04 = bike allowed, 0x40 = surf/bike music
                    for map_id in range(len(map_headers) // MAP_HEADER_SIZE):
                        flags = map_id * MAP_HEADER_SIZE + FLAGS_OFFSET
                        if bike_everywhere:
                            map_headers[flags] |= 0x04
                        if remove_surf_bike_music:
                            map_headers[flags] &= ~0x40


        # Blind Trainers
        if resolve_bool(option_or_setting("blind_trainers", False)):
            ov_21 = self.get_overlay(21)
            ov_21[0x2635e:0x26360] = b'\x09\xe0'


        # Fast Egg Hatch
        if resolve_bool(option_or_setting("fast_hatch", False)):
            for i in range(1, 668):
                narc_file = self.get_from_narc("a/0/1/6", i)
                narc_file[0x13] = 0x01


        # Guaranteed Catch
        if resolve_bool(option_or_setting("guaranteed_catch", False)):
            ov_93 = self.get_overlay(93)
            ov_93[0x15B82:0x15B84] = b'\x00\x00'


        # Guaranteed Fishing
        if resolve_bool(option_or_setting("guaranteed_fishing", False)):
            for i in range(112):
                narc_file = self.get_from_narc("a/1/2/6", i)
                if narc_file[0x05] != 0:  # 0x32 = 50%, 0x50 = 80%, 0xFF = always
                    narc_file[0x05:0x07] = b'\xff\xff'

            # Reeling Window Loop
            ov_21 = self.get_overlay(21)
            if self._rom.name[:9] == b'POKEMON\x20W':
                ov_21[0x3dfd8:0x3dfda] = b'\x03\x2e'
            else:
                ov_21[0x3dfe0:0x3dfe2] = b'\x03\x2e'


        # Guaranteed Escape
        if resolve_bool(option_or_setting("guaranteed_escape", False)):
            ov_93 = self.get_overlay(93)
            ov_93[0x0757e:0x07580] = b'\x11\xe0'


        # Gym Warps
        if resolve_bool(option_or_setting("gym_warps", False)):
            for i in [515, 518, 519, 520, 524, 525, 527, 538, 548, 552, 564, 565, 595, 606, 615]:
                loaded_file = pkgutil.get_data(__name__, f"files/a008/{i:03d}")
                narc_file = self.get_from_narc("a/0/0/8", i)
                self.otpp_patch_array(narc_file, loaded_file)

            for i in [7, 18, 19, 29, 63, 97, 98, 108, 114, 121]:
                loaded_file = pkgutil.get_data(__name__, f"files/a125/{i:03d}")
                narc_file = self.get_from_narc("a/1/2/5", i)
                self.otpp_patch_array(narc_file, loaded_file)


        # HM Use
        ov_21 = self.get_overlay(21)
        ov_21[0x036f8:0x036fa] = b'\xc0\x46'  # Makes the water interactable without a Pokémon that knows Surf
        hm_use = option_or_setting("hm_use", "vanilla")
        badge_req = self.slot_data.get("hm_badge_requirement", False)
        no_teaching = self.slot_data.get("hm_without_teaching", False)
        option_2 = ""
        option_3 = ""
        if "fast" in hm_use:
            option_1 = "_fast"
        else:
            option_1 = "_vanilla"
        if badge_req:
            option_2 = "_badge"
        if no_teaching:
            option_3 = "_no_teaching"
        loaded_file = pkgutil.get_data(__name__, f"files/a057/867{option_1}{option_2}{option_3}")
        narc_file = self.get_from_narc("a/0/5/7", 867)
        self.otpp_patch_array(narc_file, loaded_file)


        # Instant Text
        arm9 = self.get_arm9()
        arm9[0x04332] = 0x02 # Text Speed Fast
        if resolve_bool(option_or_setting("instant_text", False)):
            arm9 = self.get_arm9()
            if self._rom.name[:9] == b'POKEMON\x20W':
                arm9[0x18fda:0x18fe0] = b'\x00\x28\xc0\x46\xc0\x46'
                arm9[0x19090:0x19098] = b'\x00\x48\x00\x47\x39\x05\x0a\x02'
                extra_code = pkgutil.get_data(__name__, "files/w_insta_text_append.bin")
                arm9[0x9c538:0x9c538+len(extra_code)] = extra_code
            else:
                arm9[0x18fc0:0x18fc4] = b'\xc0\x46\xc0\x46'
                arm9[0x19074:0x1907c] = b'\x00\x48\x00\x47\x21\x05\x0a\x02'
                extra_code = pkgutil.get_data(__name__, "files/b_insta_text_append.bin")
                arm9[0x9c520:0x9c520+len(extra_code)] = extra_code


        # Pokémon Entrance Animations
        match option_or_setting("pokemon_entrance_animations", "vanilla"):
            case "disable_always":
                ov_93 = self.get_overlay(93)
                ov_93[0x3733b] = 0xe0
                for i in (0x368c8, # my poke solo 2
                          0x3671e, # my poke single 2
                          0x361ac, # opp poke single 2
                          0x35b98, 0x35c16, # wild double 5, 6
                          0x35964, # trainer single 5, 8
                          0x35686, 0x356ca):# wild single 4, 5
                    ov_93[i:i+4] = b'\0\0\0\0'

            case "disable_on_switch_and_wilds":
                ov_93 = self.get_overlay(93)
                ov_93[0x3733b] = 0xe0
                for i in (0x3671e, # my poke single 2
                          0x361ac, # opp poke single 2
                          0x35b98, 0x35c16, # wild double 5, 6
                          0x35686, 0x356ca):# wild single 4, 5
                    ov_93[i:i+4] = b'\0\0\0\0'
            case "disable_on_switch":
                ov_93 = self.get_overlay(93)
                ov_93[0x3733b] = 0xe0
            case "vanilla":
                pass


        # Remove Phenomenon Items
        if resolve_bool(option_or_setting("remove_phenomenon_items", False)):
            ov_21 = self.get_overlay(21)
            ov_21[0x22adc] = 0xb5  # Dust Clouds
            ov_21[0x22abc] = 0xc5  # Shadows


        # Remove Pick Up Animation
        if resolve_bool(option_or_setting("remove_pickup_animation", False)):
            for i in [862]:
                loaded_file = pkgutil.get_data(__name__, f"files/a057/{i:03d}")
                narc_file = self.get_from_narc("a/0/5/7", i)
                self.otpp_patch_array(narc_file, loaded_file)


        # Skip Intro
        if resolve_bool(option_or_setting("skip_intro", False)):
            name = self.patch_instance.player_name[:7]  # Player name from the yaml
            output = bytearray()
            from_int = lambda num: num.to_bytes(2, byteorder="little")
            output += b'\xa1\x6a'
            output += (b'\x01\x22' 
                       if option_or_setting("skip_intro_gender", "male").casefold() == "female" 
                       else b'\x00\x22')
            output += b'\x60\x6d\x09\x6a'
            output += from_int(0x2400 + len(name))
            output += b'\x8c\x70'
            for i in range(len(name)):
                enc = name[i].encode()
                output += from_int(0x2400 + enc[0])
                output += from_int(0x700c + 0x40 * (i*2 + 8))
                output += from_int(0x2400 + (enc[1] if len(enc) > 1 else 0))
                output += from_int(0x700c + 0x40 * (i*2 + 9))
            output += b'\xff\x24'
            output += from_int(0x700c + 0x40 * (len(name) * 2 + 8))
            output += from_int(0x700c + 0x40 * (len(name) * 2 + 9))
            addr = (0x021bc4f8, 0x21b95c0, 0x2cc8) if self._rom.name[:9] == b'POKEMON\x20W' else (0x021bc4a4, 0x21b95a0, 0x2c94)
            offset = (addr[0] - (addr[1] + addr[2] + len(output) + 4)) & 0x7FFFFF
            output += from_int(((offset >> 12) & 0x07FF) | 0xF000) + from_int(((offset >> 1) & 0x07FF) | 0xF800)
            output += b'\x01\x20\x38\xbd'
            ov_88 = self.get_overlay(88)
            ov_88[addr[2]:addr[2]+len(output)] = output


        # Extra Logic Compatibility
        if self.slot_data.get("add_ss_ticket", False):
            loaded_file = pkgutil.get_data(__name__, "files/a057/470_ss_ticket")
            narc_file = self.get_from_narc("a/0/5/7", 470)
            self.otpp_patch_array(narc_file, loaded_file)
        else:
            loaded_file = pkgutil.get_data(__name__, "files/a057/470_vanilla")
            narc_file = self.get_from_narc("a/0/5/7", 470)
            self.otpp_patch_array(narc_file, loaded_file)

        pinwheel_forest_access = self.slot_data.get("pinwheel_forest_access", "loot_sack_or_lenora")
        if "cut" in pinwheel_forest_access or "lenora" not in pinwheel_forest_access:
            loaded_file = pkgutil.get_data(__name__, f"files/a057/038_lootsack")
            narc_file = self.get_from_narc("a/0/5/7", 38)
            self.otpp_patch_array(narc_file, loaded_file)
        else:
            loaded_file = pkgutil.get_data(__name__, f"files/a057/038_lenora")
            narc_file = self.get_from_narc("a/0/5/7", 38)
            self.otpp_patch_array(narc_file, loaded_file)
        if "cut" in pinwheel_forest_access :
            loaded_file = pkgutil.get_data(__name__, f"files/a125/155_cut_trees")
            narc_file = self.get_from_narc("a/1/2/5", 155)
            self.otpp_patch_array(narc_file, loaded_file)
        else:
            loaded_file = pkgutil.get_data(__name__, f"files/a125/155_vanilla")
            narc_file = self.get_from_narc("a/1/2/5", 155)
            self.otpp_patch_array(narc_file, loaded_file)


        # Always On
        for i in [21, 163, 267, 268, 271, 280,
                  283, 300, 314, 349, 353, 356, 361, 385, 428, 429, 435]:
            loaded_file = pkgutil.get_data(__name__, f"files/a003/{i:03d}")
            narc_file = self.get_from_narc("a/0/0/3", i)
            self.otpp_patch_array(narc_file, loaded_file)

        suffix = ""
        if self.general_options.get("funny_dialog", False) == "true":
            suffix = "_funny"
        for i in [67, 112]:
            loaded_file = pkgutil.get_data(__name__, f"files/a003/{i:03d}{suffix}")
            narc_file = self.get_from_narc("a/0/0/3", i)
            self.otpp_patch_array(narc_file, loaded_file)

        for i in [12, 14, 18, 20, 32, 34, 36, 58, 62, 70, 76, 88, 94, 102, 112, 120,
                    124, 126, 128, 154, 180, 192, 194, 214, 216, 226, 228, 240, 242, 246,
                    264, 288, 290, 304, 308, 310, 316, 322, 330, 332, 334, 362, 382,
                    384, 386, 388, 390, 394, 396, 400, 404, 410, 416, 424, 426, 428, 456,
                    474, 502, 504, 508, 510, 526, 528, 530, 546, 554, 556, 634, 638, 642,
                    648, 652, 658, 670, 684, 688, 690, 692, 696, 706, 710,
                    748, 770, 774, 780, 782, 792, 794, 836, 864, 868]:
            loaded_file = pkgutil.get_data(__name__, f"files/a057/{i:03d}")
            narc_file = self.get_from_narc("a/0/5/7", i)
            self.otpp_patch_array(narc_file, loaded_file)

        for i in [146, 251, 252, 264, 277]:
            loaded_file = pkgutil.get_data(__name__, f"files/a125/{i:03d}")
            narc_file = self.get_from_narc("a/1/2/5", i)
            self.otpp_patch_array(narc_file, loaded_file)


        script_bytes_866 = self.get_from_narc("a/0/5/7", 866)
        script_file_866 = disassemble(script_bytes_866)

        script_0_label = script_file_866.script_links[0]
        script_0_address = script_file_866.find_label(script_0_label)
        flags_routine_label = script_file_866.lines[script_0_address + 1].parts[1]
        flags_routine_address = script_file_866.find_label(flags_routine_label)
        insert_address = flags_routine_address
        while script_file_866.lines[insert_address].parts[0] != "VMReturn":
            insert_address += 1
        script_file_866.lines[insert_address:insert_address] = [
            Line("command", ["FlagSet", 2402]),
            Line("command", ["WorkSetConst", 0x407B, 3]),
            Line("command", ["WorkSetConst", 0x407A, 2]),
            Line("command", ["FlagSet", 508]),
            Line("command", ["FlagSet", 511]),
            Line("command", ["FlagSet", 514]),
            Line("command", ["FlagSet", 515]),
            Line("command", ["FlagSet", 521]),
            Line("command", ["FlagSet", 520]),
            Line("command", ["FlagSet", 522]),
            Line("command", ["FlagSet", 638]),
            Line("command", ["FlagSet", 898]),
            Line("command", ["FlagReset", 523]),
            Line("command", ["FlagReset", 524]),
            Line("command", ["FlagReset", 525]),
            Line("command", ["FlagReset", 528]),
            Line("command", ["FlagReset", 2436]),
            Line("command", ["FlagSet", 574]),
            Line("command", ["FlagSet", 635]),
            Line("command", ["FlagReset", 675]),
            Line("command", ["FlagSet", 561]),
            Line("command", ["FlagSet", 563]),
            Line("command", ["WorkSetConst", 0x40E7, 1]),
        ]
        script_bytes_866[:] = assemble(script_file_866)


        if not any(p.name == "Pokemon BW Extra Logic Plugin" for p in self.all_plugins):
            for i in [141, 151, 388, 389, 390, 391, 392, 393, 394, 395]:
                loaded_file = pkgutil.get_data(__name__, f"files/a003/{i:03d}")
                narc_file = self.get_from_narc("a/0/0/3", i)
                self.otpp_patch_array(narc_file, loaded_file)
            for i in [272, 292, 712, 714, 716, 718, 720, 722, 724, 726, 875]:
                loaded_file = pkgutil.get_data(__name__, f"files/a057/{i:03d}")
                narc_file = self.get_from_narc("a/0/5/7", i)
                self.otpp_patch_array(narc_file, loaded_file)
            for i in [16, 28, 62, 317, 321, 356, 357, 358, 359, 360, 361, 362, 363, 389, 397]:
                loaded_file = pkgutil.get_data(__name__, f"files/a125/{i:03d}")
                narc_file = self.get_from_narc("a/1/2/5", i)
                self.otpp_patch_array(narc_file, loaded_file)




# Just run this python script and it will pack this plugin into an apworld file for you.
# Note that any file or folder that contains "_temp" in its name will be ignored and the archipelago.json that's
# bundled will be overwritten.
if __name__ == '__main__':
    from data.build import build

    build(Plugin.name, Plugin.version, Plugin.author)
