from weapon import Weapon
from armor import Armor
from enemy import Enemy, Boss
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
    # Nemici
    # -------------------------------------------------------------------------

    # Ogni template definisce il "carattere" del nemico:
    # base_hp, base_str (attacco fisico), base_int (attacco magico),
    # base_pdef, base_mdef, attack_type preferito
    ENEMY_TEMPLATES = [
        {'name': 'Goblin',        'base_hp': 20, 'base_str': 6,  'base_int': 2,  'base_pdef': 1, 'base_mdef': 0, 'attack_type': 'physical'},
        {'name': 'Skeleton',      'base_hp': 18, 'base_str': 7,  'base_int': 0,  'base_pdef': 3, 'base_mdef': 0, 'attack_type': 'physical'},
        {'name': 'Wolf',          'base_hp': 22, 'base_str': 8,  'base_int': 0,  'base_pdef': 1, 'base_mdef': 0, 'attack_type': 'physical'},
        {'name': 'Dark Mage',     'base_hp': 16, 'base_str': 2,  'base_int': 9,  'base_pdef': 0, 'base_mdef': 3, 'attack_type': 'magic'},
        {'name': 'Troll',         'base_hp': 35, 'base_str': 10, 'base_int': 0,  'base_pdef': 5, 'base_mdef': 1, 'attack_type': 'physical'},
        {'name': 'Wraith',        'base_hp': 20, 'base_str': 4,  'base_int': 8,  'base_pdef': 1, 'base_mdef': 4, 'attack_type': 'magic'},
        {'name': 'Bandit',        'base_hp': 24, 'base_str': 8,  'base_int': 1,  'base_pdef': 2, 'base_mdef': 0, 'attack_type': 'physical'},
        {'name': 'Giant Spider',  'base_hp': 19, 'base_str': 7,  'base_int': 3,  'base_pdef': 2, 'base_mdef': 1, 'attack_type': 'physical'},
        {'name': 'Necromancer',   'base_hp': 18, 'base_str': 1,  'base_int': 11, 'base_pdef': 0, 'base_mdef': 5, 'attack_type': 'magic'},
        {'name': 'Orc Warrior',   'base_hp': 30, 'base_str': 11, 'base_int': 0,  'base_pdef': 4, 'base_mdef': 0, 'attack_type': 'physical'},
    ]

    BOSS_TEMPLATES = [
        {'name': 'Goblin King',      'base_hp': 80,  'base_str': 14, 'base_int': 5,  'base_pdef': 6,  'base_mdef': 2,  'attack_type': 'physical'},
        {'name': 'Lich Lord',        'base_hp': 70,  'base_str': 3,  'base_int': 18, 'base_pdef': 2,  'base_mdef': 10, 'attack_type': 'magic'},
        {'name': 'Stone Golem',      'base_hp': 100, 'base_str': 16, 'base_int': 0,  'base_pdef': 14, 'base_mdef': 4,  'attack_type': 'physical'},
        {'name': 'Shadow Dragon',    'base_hp': 90,  'base_str': 15, 'base_int': 12, 'base_pdef': 8,  'base_mdef': 8,  'attack_type': 'physical'},
        {'name': 'Demon Sorcerer',   'base_hp': 75,  'base_str': 8,  'base_int': 20, 'base_pdef': 4,  'base_mdef': 12, 'attack_type': 'magic'},
    ]

    # Prefissi per nemici di alto livello (aggiunto al nome base)
    ENEMY_LEVEL_PREFIXES = {
        range(1,  11): '',
        range(11, 21): 'Elite ',
        range(21, 31): 'Champion ',
        range(31, 51): 'Ancient ',
        range(51, 101): 'Legendary ',
    }

    def _enemy_prefix(self, level: int) -> str:
        """Restituisce il prefisso di difficoltà in base al livello."""
        for r, prefix in self.ENEMY_LEVEL_PREFIXES.items():
            if level in r:
                return prefix
        return 'Mythic '  # livello 100+

    def _scale_enemy_stat(self, base: int, level: int) -> int:
        """Scala una statistica nemica con il livello (+12% per livello)."""
        return max(1, round(base * (1 + (level - 1) * 0.12)))

    def create_enemy(self, level: int = 1) -> Enemy:
        """
        Genera un nemico casuale scalato per il livello indicato.
        Tutte le statistiche crescono del 12% per livello.
        """
        template = choices(self.ENEMY_TEMPLATES, k=1)[0]
        prefix = self._enemy_prefix(level)
        name = f"{prefix}{template['name']}"

        health          = self._scale_enemy_stat(template['base_hp'],   level)
        physical_defense = self._scale_enemy_stat(template['base_pdef'], level) if template['base_pdef'] > 0 else 0
        magic_defense    = self._scale_enemy_stat(template['base_mdef'], level) if template['base_mdef'] > 0 else 0

        enemy = Enemy(
            name=name,
            health=health,
            physical_attack=(0, 0),  # placeholder: il danno viene calcolato via Stats
            magic_attack=(0, 0),
            physical_defense=physical_defense,
            magic_defense=magic_defense,
            attack_type=template['attack_type'],
        )

        # Imposta le stat di attacco direttamente sull'oggetto Stats
        enemy.stats.base_stats['strength']     = self._scale_enemy_stat(template['base_str'], level)
        enemy.stats.base_stats['intelligence'] = self._scale_enemy_stat(template['base_int'], level)

        return enemy

    def create_boss(self, level: int = 10) -> Boss:
        """
        Genera un boss scalato per il livello indicato.
        I boss hanno stat base molto più elevate e un'abilità speciale casuale.
        Pensato per essere chiamato ogni 10 livelli.
        """
        template = choices(self.BOSS_TEMPLATES, k=1)[0]
        name = f"{template['name']}"

        # I boss hanno un bonus extra di HP rispetto ai nemici normali
        health           = self._scale_enemy_stat(template['base_hp'],   level) 
        physical_defense = self._scale_enemy_stat(template['base_pdef'], level) if template['base_pdef'] > 0 else 0
        magic_defense    = self._scale_enemy_stat(template['base_mdef'], level) if template['base_mdef'] > 0 else 0

        # L'abilità del boss è sempre damage o debuff (si adatta al suo stile)
        if template['attack_type'] == 'physical':
            ability_type = choices(['damage', 'debuff'], weights=[60, 40], k=1)[0]
        else:
            ability_type = choices(['damage', 'debuff'], weights=[40, 60], k=1)[0]

        special_ability = self.create_ability(level=level, effect_type=ability_type)

        boss = Boss(
            name=name,
            health=health,
            physical_attack=(0, 0),
            magic_attack=(0, 0),
            physical_defense=physical_defense,
            magic_defense=magic_defense,
            attack_type=template['attack_type'],
            special_ability=special_ability,
        )

        boss.stats.base_stats['strength']     = self._scale_enemy_stat(template['base_str'], level)
        boss.stats.base_stats['intelligence'] = self._scale_enemy_stat(template['base_int'], level)

        return boss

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