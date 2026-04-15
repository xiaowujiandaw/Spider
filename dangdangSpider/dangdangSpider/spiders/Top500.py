import scrapy


class Top500Spider(scrapy.Spider):
    name = "Top500"
    allowed_domains = ["bang.dangdang.com"]
    start_urls = ["http://bang.dangdang.com/books/fivestars/01.00.00.00.00.00-all-0-0-1-1"]
    base_url = 'http://bang.dangdang.com/books/fivestars/01.00.00.00.00.00-all-0-0-1-'
    def parse(self, response):
        book_lists = response.xpath("//ul[@class='bang_list clearfix bang_list_mode']/li")
        for book in book_lists:
            book_name = book.xpath(".//div[@class='name']/a/text()").extract_first()
            book_href =book.xpath(".//div[@class='pic']/a/@href").extract_first()
            book_number_of_comments = book.xpath(".//div[@class='star']/a/text()").extract_first()
            book_tuijian = book.xpath(".//div[@class='star']/span/text()").extract_first()
            book_author = book.xpath(".//div[@class='publisher_info']/a/@title").extract_first()
            book_time = book.xpath(".//div[@class='publisher_info']/span/text()").extract_first()
            book_publisher = book.xpath(".//div[@class='publisher_info'][2]/a[@target='_blank']/text()").extract_first()
            book_price = book.xpath(".//div[@class='price']/p[1]/span[@class='price_n']/text()").extract_first()
            book_src = book.xpath(".//div[@class='pic']/a/img/@src").extract_first()

            base_data = {
                "book_name": book_name,
                "book_href": book_href,
                "book_number_of_comments": book_number_of_comments,
                "book_tuijian": book_tuijian,
                "book_author": book_author,
                "book_time": book_time,
                "book_publisher": book_publisher,
                "book_price": book_price,
                "book_src": book_src
            }
            # 爬二级页面
            yield scrapy.Request(url=book_href, callback=self.parse_book, meta={"base_data": base_data})

    def parse_book(self, response):
        base_data = response.meta.get("base_data",{})
        book_Recommendation = response.xpath("//span[@class='head_title_name']/text()")
        BookInfo = {

        }
