import scrapy


class ZhilianSpider(scrapy.Spider):
    name = "zhilian"
    allowed_domains = ["www.zhaopin.com"]
    start_urls = ["https://www.zhaopin.com/sou/jl763/kw01800U80EG06G03F01N0/p1?srccode=401801"]

    def parse(self, response):
        pass
