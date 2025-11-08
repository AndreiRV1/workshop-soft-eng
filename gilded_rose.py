# -*- coding: utf-8 -*-

class GildedRose(object):

    def __init__(self, items):
        self.items = items
# 
    # def update_quality(self):
        # for item in self.items:
            # if item.name != "Aged Brie" and item.name != "Backstage passes to a TAFKAL80ETC concert":
                # if item.quality > 0:
                    # if item.name != "Sulfuras, Hand of Ragnaros":
                        # item.quality = item.quality - 1
            # else:
                # if item.quality < 50:
                    # item.quality = item.quality + 1
                    # if item.name == "Backstage passes to a TAFKAL80ETC concert":
                        # if item.sell_in < 11:
                            # if item.quality < 50:
                                # item.quality = item.quality + 1
                        # if item.sell_in < 6:
                            # if item.quality < 50:
                                # item.quality = item.quality + 1
            # if item.name != "Sulfuras, Hand of Ragnaros":
                # item.sell_in = item.sell_in - 1
            # if item.sell_in < 0:
                # if item.name != "Aged Brie":
                    # if item.name != "Backstage passes to a TAFKAL80ETC concert":
                        # if item.quality > 0:
                            # if item.name != "Sulfuras, Hand of Ragnaros":
                                # item.quality = item.quality - 1
                    # else:
                        # item.quality = item.quality - item.quality
                # else:
                    # if item.quality < 50:
                        # item.quality = item.quality + 1
    def update_quality(self):
        for item in self.items:
            if "Sulfuras" not in item.name:
                item.sell_in -= 1

            decrease_in_quality = 1

            if "Conjured" in item.name:
                decrease_in_quality *= 2
            if item.sell_in < 0:
                decrease_in_quality *= 2

            if "Aged" in item.name or "Sulfuras" in item.name:
                decrease_in_quality *= -1

            if "Backstage" in item.name:
                if item.sell_in > 10:
                    decrease_in_quality = -1
                elif item.sell_in <=10 and item.sell_in > 5:
                    decrease_in_quality = -2
                elif item.sell_in <=5:
                    decrease_in_quality = -3

            item.quality -= decrease_in_quality

            if "Sulfuras" in item.name:
                item.quality = min(item.quality, 80)
                continue


            if item.quality <= 0:
                item.quality = max(0, item.quality)
            if item.quality >= 50:
                item.quality = min(item.quality, 50)

            if item.sell_in < 0 and "Backstage" in item.name:
                item.quality = 0


class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)
