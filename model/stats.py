
class Stats:
    def __init__(self, strength=10, dexterity=10, intelligence=10):
        self.base_stats = {
            "strength": strength,
            "dexterity": dexterity,
            "intelligence": intelligence,
        }
        #dict[StatsType, list[tuple[valore, durata]]]
        self.active_modifier = {}

    def apply_modifier(self, stat_type: str, value: int, duration: int):
        """Applies a temporary modifier to a specific stat for a given duration."""
        if stat_type in self.base_stats:
            if stat_type not in self.active_modifier:
                self.active_modifier[stat_type] = []
            self.active_modifier[stat_type].append((value, duration))
        else:
            raise ValueError(f"Invalid stat type: {stat_type}")
    
    def get_stat(self, stat_type: str) -> int:
        """Calculates the current value of a stat, including any active modifiers."""
        if stat_type not in self.base_stats:
            raise ValueError(f"Invalid stat type: {stat_type}")
        
        total_modifier = sum(mod[0] for mod in self.active_modifier.get(stat_type, []))
        return self.base_stats[stat_type] + total_modifier
    
    def get_modifier(self) -> int:
        """Calculates the total modifier from all active modifiers across all stats."""
        return sum(mod[0] for mods in self.active_modifier.values() for mod in mods)
    
    def remove_modifier(self, attribute: str, value: int):
        """Removes a specific modifier from a stat."""
        if attribute in self.active_modifier:
            self.active_modifier[attribute] = [mod for mod in self.active_modifier[attribute] if mod[0] != value]
            if not self.active_modifier[attribute]:
                del self.active_modifier[attribute]

    def tick(self):
        """Reduces the duration of active modifiers by one turn and removes expired modifiers."""
        for stat_type in list(self.active_modifier.keys()):
            self.active_modifier[stat_type] = [(value, duration - 1) for value, duration in self.active_modifier[stat_type] if duration > 1]
            if not self.active_modifier[stat_type]:
                del self.active_modifier[stat_type]
    