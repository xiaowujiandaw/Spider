# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class DangdangspiderItem(scrapy.Item):
    # define the fields for your item here like:
    # name = scrapy.Field()
    book_name = scrapy.Field()
    book_href = scrapy.Field()
    book_number_of_comments = scrapy.Field()
    book_tuijian = scrapy.Field()
    book_author = scrapy.Field()
    book_time = scrapy.Field()
    book_publisher = scrapy.Field()
    book_price = scrapy.Field()
    book_src = scrapy.Field()
    book_Recommendation = scrapy.Field()
