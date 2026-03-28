from weapon import Weapon
from armor import Armor
from random import choices, randint

class Factory:

    # Rarità: peso di drop e moltiplicatore sul danno/difesa base
    RARITIES = {
        'Common':    {'weight': 50,  'multiplier': 1.0},
        'Uncommon':  {'weight': 25,  'multiplier': 1.3},
        'Rare':      {'weight': 15,  'multiplier': 1.6},
        'Epic':      {'weight':  8,  'multiplier': 2.0},
        'Legendary': {'weight':  2,  'multiplier': 2.5},
    }

    # Configurazione per tipo di arma: (weapon_type, weapon_attribute, danno base min, danno base max)
    WEAPON_TEMPLATES = {
        'melee':  {'weapon_type': 'melee',  'weapon_attribute': 'strength',     'base_min': 4,  'base_max': 8},
        'ranged': {'weapon_type': 'ranged', 'weapon_attribute': 'dexterity',    'base_min': 3,  'base_max': 6},
        'magic':  {'weapon_type': 'magic',  'weapon_attribute': 'intelligence', 'base_min': 5,  'base_max': 10},
    }

    WEAPON_NAMES = {
        'melee':  ['Sword', 'Axe', 'Mace', 'Greatsword', 'Longsword', 'Warhammer', 'Dagger', 'Spear'],
        'ranged': ['Bow', 'Crossbow', 'Shortbow', 'Longbow', 'Throwing Knife', 'Javelin'],
        'magic':  ['Staff', 'Wand', 'Tome', 'Orb', 'Scepter', 'Crystal'],
    }

    # Prefissi per nome arma in base alla rarità
    WEAPON_PREFIXES = {
        'Common':    ['Worn', 'Rusty', 'Old', 'Basic'],
        'Uncommon':  ['Sturdy', 'Reinforced', 'Steel'],
        'Rare':      ['Enchanted', 'Mystic', 'Mithril'],
        'Epic':      ['Ancient', 'Blessed', 'Adamantine'],
        'Legendary': ['Divine', 'Celestial', 'Mythic'],
    }

    # Configurazione armature: difesa fisica base, difesa magica base
    ARMOR_TEMPLATES = [
        {'name': 'Chestplate',   'base_pdef': 8,  'base_mdef': 0},
        {'name': 'Chainmail',    'base_pdef': 6,  'base_mdef': 2},
        {'name': 'Leather Armor','base_pdef': 4,  'base_mdef': 0},
        {'name': 'Robe',         'base_pdef': 2,  'base_mdef': 6},
        {'name': 'Scale Mail',   'base_pdef': 7,  'base_mdef': 1},
        {'name': 'Plate Mail',   'base_pdef': 10, 'base_mdef': 0},
    ]

    ARMOR_PREFIXES = {
        'Common':    ['Iron', 'Worn', 'Old', 'Crude'],
        'Uncommon':  ['Steel', 'Solid', 'Tempered'],
        'Rare':      ['Mithril', 'Runic', 'Arcane'],
        'Epic':      ['Adamantine', 'Ancient', 'Shadowed'],
        'Legendary': ['Celestial', 'Divine', 'Dragonscale'],
    }

    def __init__(self):
        pass

    def _pick_rarity(self) -> str:
        """Seleziona una rarità casuale in base ai pesi definiti."""
        rarities = list(self.RARITIES.keys())
        weights = [self.RARITIES[r]['weight'] for r in rarities]
        return choices(rarities, weights=weights, k=1)[0]

    def _apply_rarity(self, base_value: int, multiplier: float) -> int:
        """Applica il moltiplicatore di rarità a un valore base, restituendo sempre almeno 1."""
        return max(1, round(base_value * multiplier))

    def create_weapon(self, level: int = 1, weapon_type: str = None) -> Weapon:
        """
        Genera un'arma casuale scalata per il livello indicato.
        - level: livello del giocatore, aumenta i danni base
        - weapon_type: forza un tipo specifico ('melee', 'ranged', 'magic'), altrimenti casuale
        """
        if weapon_type is None:
            weapon_type = choices(list(self.WEAPON_TEMPLATES.keys()), k=1)[0]
        elif weapon_type not in self.WEAPON_TEMPLATES:
            raise ValueError(f"weapon_type must be one of: {list(self.WEAPON_TEMPLATES.keys())}")

        rarity = self._pick_rarity()
        multiplier = self.RARITIES[rarity]['multiplier']
        template = self.WEAPON_TEMPLATES[weapon_type]

        # Scala il danno base con il livello (+10% per livello)
        level_scale = 1 + (level - 1) * 0.1
        base_min = round(template['base_min'] * level_scale)
        base_max = round(template['base_max'] * level_scale)

        min_damage = self._apply_rarity(base_min, multiplier)
        max_damage = self._apply_rarity(base_max, multiplier)

        prefix = choices(self.WEAPON_PREFIXES[rarity], k=1)[0]
        base_name = choices(self.WEAPON_NAMES[weapon_type], k=1)[0]
        name = f"{prefix} {base_name}"

        return Weapon(
            name=name,
            item_type='Weapon',
            rarity=rarity,
            min_damage=min_damage,
            max_damage=max_damage,
            weapon_type=template['weapon_type'],
            weapon_attribute=template['weapon_attribute'],
        )

    def create_armor(self, level: int = 1) -> Armor:
        """
        Genera un'armatura casuale scalata per il livello indicato.
        - level: livello del giocatore, aumenta la difesa base
        """
        rarity = self._pick_rarity()
        multiplier = self.RARITIES[rarity]['multiplier']
        template = choices(self.ARMOR_TEMPLATES, k=1)[0]

        level_scale = 1 + (level - 1) * 0.1
        base_pdef = round(template['base_pdef'] * level_scale)
        base_mdef = round(template['base_mdef'] * level_scale)

        physical_defense = self._apply_rarity(base_pdef, multiplier)
        magic_defense    = self._apply_rarity(base_mdef, multiplier) if base_mdef > 0 else 0

        prefix = choices(self.ARMOR_PREFIXES[rarity], k=1)[0]
        name = f"{prefix} {template['name']}"

        return Armor(
            name=name,
            item_type='Armor',
            rarity=rarity,
            physical_defense=physical_defense,
            magic_defense=magic_defense,
        )

    def create_consumable(self):
        pass  # non ancora implementato, previsto per future versioni

    # -------------------------------------------------------------------------
    # Abilità
    # -------------------------------------------------------------------------

    ABILITY_NAMES = {
        'damage': [
            'Fireball', 'Thunder Strike', 'Shadow Bolt', 'Arcane Blast',
            'Soul Rend', 'Venomous Lash', 'Void Spike', 'Divine Smite',
        ],
        'heal': [
            'Mend Wounds', 'Holy Light', 'Second Wind', 'Nature\'s Touch',
            'Blood Pact', 'Resurgence', 'Vital Surge',
        ],
        'buff': [
            'Battle Cry', 'Arcane Focus', 'Swift Footing', 'Iron Skin',
            'Berserker Rage', 'Inner Power', 'Mystic Veil',
        ],
        'debuff': [
            'Shatter Armor', 'Weaken', 'Curse of Frailty', 'Expose Weakness',
            'Runic Drain', 'Mind Fracture', 'Corrode',
        ],
    }

    # Parametri base per tipo: (effect_value base, cooldown base)
    ABILITY_BASE = {
        'damage':  {'value': 10, 'cooldown': 2},
        'heal':    {'value': 12, 'cooldown': 3},
        'buff':    {'value': 4,  'cooldown': 4},
        'debuff':  {'value': 3,  'cooldown': 3},
    }

    # Possibili target del buff (stat del player)
    BUFF_TARGETS  = ['strength', 'dexterity', 'intelligence']

    # Possibili target del debuff (difesa del nemico)
    DEBUFF_TARGETS = ['physical_defense', 'magic_defense']

    def create_ability(self, level: int = 1, effect_type: str = None) -> dict:
        """
        Genera un'abilità casuale scalata per il livello indicato.

        Campi del dizionario restituito:
          - name         : str
          - effect_type  : 'damage' | 'heal' | 'buff' | 'debuff'
          - effect_value : int  (danno, cura, valore del buff/debuff)
          - target       : str  (stat bersaglio per buff/debuff, None altrimenti)
          - reload_time  : int  (turni di cooldown)
          - current_cooldown : int  (0 = pronta all'uso)
          - duration     : int | None  (turni di durata; solo buff/debuff)
        """
        valid_types = list(self.ABILITY_BASE.keys())
        if effect_type is None:
            effect_type = choices(valid_types, k=1)[0]
        elif effect_type not in valid_types:
            raise ValueError(f"effect_type must be one of: {valid_types}")

        base = self.ABILITY_BASE[effect_type]
        level_scale = 1 + (level - 1) * 0.1

        effect_value = max(1, round(base['value'] * level_scale))
        reload_time  = base['cooldown']
        name         = choices(self.ABILITY_NAMES[effect_type], k=1)[0]

        # Campi specifici per tipo
        if effect_type == 'buff':
            target   = choices(self.BUFF_TARGETS, k=1)[0]
            duration = randint(2, 4)
        elif effect_type == 'debuff':
            target   = choices(self.DEBUFF_TARGETS, k=1)[0]
            duration = randint(2, 3)
        else:
            # damage e heal: istantanei, nessun target specifico, nessuna durata
            target   = None
            duration = None

        return {
            "name":            name,
            "effect_type":     effect_type,
            "effect_value":    effect_value,
            "target":          target,
            "reload_time":     reload_time,
            "current_cooldown": 0,
            "duration":        duration,
        }