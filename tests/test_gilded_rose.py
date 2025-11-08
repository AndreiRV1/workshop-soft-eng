# -*- coding: utf-8 -*-
import unittest

from gilded_rose import Item, GildedRose


class GildedRoseTest(unittest.TestCase):
    def test_foo(self):
        items = [Item("foo", 0, 0)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual("foo", items[0].name)

    def test_aged_brie(self):
        items = [Item("Aged Brie",2,0)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(1,items[0].quality)
        self.assertEqual(1,items[0].sell_in)

    def test_aged_brie_longterm(self):
        items = [Item("Aged Brie",2,0)]
        gilded_rose = GildedRose(items)
        for i in range(0,100):
            gilded_rose.update_quality()
        self.assertEqual(50,items[0].quality)

    def test_Sulfuras(self):
        items = [Item("Sulfuras, Hand of Ragnaros",0,3)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(4,items[0].quality)
        self.assertEqual(0,items[0].sell_in)

    def test_Sulfuras_longterm(self):
        items = [Item("Sulfuras, Hand of Ragnaros",0,3)]
        gilded_rose = GildedRose(items)
        for i in range(0,100):
            gilded_rose.update_quality()
        self.assertEqual(80,items[0].quality)
        self.assertEqual(0,items[0].sell_in)

    def test_item_before_sell_in(self):
        items = [Item("Vest",10,3)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(2,items[0].quality)
        self.assertEqual(9,items[0].sell_in)

    def test_item_after_sell_in(self):
        items = [Item("Vest",-1,3)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(1,items[0].quality)
        self.assertEqual(-2,items[0].sell_in)

    def test_conjured_after_sell_in(self):
        items = [Item("Conjured Vest",-1,10)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(6,items[0].quality)
        self.assertEqual(-2,items[0].sell_in)
    
    def test_conjured_before_sell_in(self):
        items = [Item("Conjured Vest",20,10)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(8,items[0].quality)
        self.assertEqual(19,items[0].sell_in)
    
    def test_conjured_clamp(self):
        items = [Item("Conjured Vest",20,1)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(0,items[0].quality)
        self.assertEqual(19,items[0].sell_in)

    def test_conjured_expired_clamp(self):
        items = [Item("Conjured Vest",-1,2)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(0,items[0].quality)
        self.assertEqual(-2,items[0].sell_in)

    def test_backstage_default(self):
        items = [Item("Backstage passes to a TAFKAL80ETC concert",20,20)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(21,items[0].quality)
        self.assertEqual(19,items[0].sell_in)

    def test_backstage_less_than_10_days(self):
        items = [Item("Backstage passes to a TAFKAL80ETC concert",9,20)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(22,items[0].quality)
        self.assertEqual(8,items[0].sell_in)

    def test_backstage_less_than_5_days(self):
        items = [Item("Backstage passes to a TAFKAL80ETC concert",4,20)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(23,items[0].quality)
        self.assertEqual(3,items[0].sell_in)

    def test_backstage_expired(self):
        items = [Item("Backstage passes to a TAFKAL80ETC concert",0,50)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual(0,items[0].quality)
        self.assertEqual(-1,items[0].sell_in)
    


        
if __name__ == '__main__':
    unittest.main()
