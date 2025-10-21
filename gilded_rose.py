# -*- coding: utf-8 -*-

class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)


class GildedRose:
    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            if item.name == "Sulfuras, Hand of Ragnaros":
                continue  # Sulfuras

            # Adjust quality based on item type
            if item.name == "Aged Brie":
                self.update_aged_brie(item)
            elif item.name == "Backstage passes to a TAFKAL80ETC concert":
                self.update_backstage_pass(item)
            elif "Conjured" in item.name:
                self.update_conjured(item)
            else:
                self.update_normal(item)

            # decrease sell_in for all non-Sulfuras
            item.sell_in -= 1

    # --- Helper methods per item type ---

    def update_normal(self, item):
        degrade = 1 if item.sell_in > 0 else 2
        item.quality = max(0, item.quality - degrade)

    def update_conjured(self, item):
        degrade = 2 if item.sell_in > 0 else 4
        item.quality = max(0, item.quality - degrade)

    def update_aged_brie(self, item):
        increase = 1
        if item.sell_in <= 0:
            increase = 2
        item.quality = min(50, item.quality + increase)

    def update_backstage_pass(self, item):
        if item.sell_in <= 0:
            item.quality = 0
            return

        increase = 1
        if item.sell_in <= 10:
            increase += 1
        if item.sell_in <= 5:
            increase += 1

        item.quality = min(50, item.quality + increase)

