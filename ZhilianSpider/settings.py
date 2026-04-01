# Scrapy settings for ZhilianSpider project
#
# For simplicity, this file contains only settings considered important or
# commonly used. You can find more settings consulting the documentation:
#
#     https://docs.scrapy.org/en/latest/topics/settings.html
#     https://docs.scrapy.org/en/latest/topics/downloader-middleware.html
#     https://docs.scrapy.org/en/latest/topics/spider-middleware.html

BOT_NAME = "ZhilianSpider"

SPIDER_MODULES = ["ZhilianSpider.spiders"]
NEWSPIDER_MODULE = "ZhilianSpider.spiders"

ADDONS = {}

# Crawl responsibly by identifying yourself (and your website) on the user-agent
# USER_AGENT = "ZhilianSpider (+http://www.yourdomain.com)"
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0"

# Obey robots.txt rules
# ROBOTSTXT_OBEY = True

# Concurrency and throttling settings
# CONCURRENT_REQUESTS = 16
CONCURRENT_REQUESTS_PER_DOMAIN = 1
DOWNLOAD_DELAY = 1

# Disable cookies (enabled by default)
COOKIES_ENABLED = True

# Disable Telnet Console (enabled by default)
# TELNETCONSOLE_ENABLED = False

# Override the default request headers:
DEFAULT_REQUEST_HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
    "Cookie": "x-zp-client-id=08ed1b44-e6fa-46e4-a2b0-4a4dcc64e885; sajssdk_2015_cross_new_user=1; sensorsdata2015jssdkchannel=%7B%22prop%22%3A%7B%22_sa_channel_landing_url%22%3A%22%22%7D%7D; _uab_collina=177486704774973686173635; smidV2=20260330183729fff9ca617a43ce1e7f41f8be509bc7680016f1f1883ec2600; x-zp-device-sn=4835046946024196963d3d02126e6763; .thumbcache_6ae5bae2234b6b08bc266e51013b081d=BLARtupU+snW7P+wcG80TUdAQw50SaM7U8/wmWxmePHWRgAPBQNWU3hyaqzQ+WxUNyJInJzuLATm/HeyZjFqdQ%3D%3D; LastCity=%E5%B9%BF%E5%B7%9E; LastCity%5Fid=763; sts_deviceid=19d3e52df45684-028a1a2d01d811-4c657b58-1327104-19d3e52df46b92; sts_sg=1; sts_chnlsid=Unknown; zp_src_url=https%3A%2F%2Fpassport.zhaopin.com%2F; ZP_OLD_FLAG=false; FSSBBIl1UgzbN7NS=5_BiaE0IYZNn.jVNFhZxpoU1yWwhcVdyP_BcnECNet6jXaxlRZtOb2_RKmX4AMMScXXW3u4lJ8iK7HyKQLU6WBG; locationInfo_search={%22code%22:%22%22}; sensorsdata2015jssdkcross=%7B%22distinct_id%22%3A%221251863916%22%2C%22first_id%22%3A%2219d3e51e531999-0a835609215c5b8-4c657b58-1327104-19d3e51e5321108%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E7%9B%B4%E6%8E%A5%E6%B5%81%E9%87%8F%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC_%E7%9B%B4%E6%8E%A5%E6%89%93%E5%BC%80%22%2C%22%24latest_referrer%22%3A%22%22%7D%2C%22identities%22%3A%22eyIkaWRlbnRpdHlfY29va2llX2lkIjoiMTlkM2U1MWU1MzE5OTktMGE4MzU2MDkyMTVjNWI4LTRjNjU3YjU4LTEzMjcxMDQtMTlkM2U1MWU1MzIxMTA4IiwiJGlkZW50aXR5X2xvZ2luX2lkIjoiMTI1MTg2MzkxNiJ9%22%2C%22history_login_id%22%3A%7B%22name%22%3A%22%24identity_login_id%22%2C%22value%22%3A%221251863916%22%7D%2C%22%24device_id%22%3A%2219d3e51e531999-0a835609215c5b8-4c657b58-1327104-19d3e51e5321108%22%7D; ZL_REPORT_GLOBAL={%22jobs%22:{%22recommandActionidShare%22:%2253065cd5-f043-48f9-ba90-4bf91baa3384-job%22}}; at=3791b0114d0f47409391532e52f54ef8; rt=f574af7ca6644ef2bf8889b72f385360; FSSBBIl1UgzbN7NT=5FQjMBbvtb4ZqqqDwH6DZgAhsltcZ4sKZ2SiAbGzhEFoGufDCitRoJ23iSyT8tKgpGuKjVebbwGbyf9YkgaBntPq6ccUOV4T.Bbi.nFTtprDDEYEH17vbCDabnBpM6twEh3pVYCNSETtMabaxfgAMAu3A0uVUuU6bKrUiI0cFsV4IZnVADGfA5.Lt9_28f42G8rEhNXiR9d74hDIEjQncSudyDQi9QkJh32dHDmZe6Exw2bAbS7QzU6C0c86ZiiZFBVXHbtqQlA9CC3PfMaBdMivhPsr2vVijtevTq_SgfQlc61R5512JqqTIoqSw8I1RYViIynKDNYxurFIVTWt6bL"
}

# Enable or disable spider middlewares
# See https://docs.scrapy.org/en/latest/topics/spider-middleware.html
# SPIDER_MIDDLEWARES = {
#    "ZhilianSpider.middlewares.ZhilianspiderSpiderMiddleware": 543,
# }

# Enable or disable downloader middlewares
# See https://docs.scrapy.org/en/latest/topics/downloader-middleware.html
# DOWNLOADER_MIDDLEWARES = {
#    "ZhilianSpider.middlewares.ZhilianspiderDownloaderMiddleware": 543,
# }

# Enable or disable extensions
# See https://docs.scrapy.org/en/latest/topics/extensions.html
# EXTENSIONS = {
#    "scrapy.extensions.telnet.TelnetConsole": None,
# }

# Configure item pipelines
# See https://docs.scrapy.org/en/latest/topics/item-pipeline.html
ITEM_PIPELINES = {
    "ZhilianSpider.pipelines.ZhilianspiderPipeline": 300,
}

# Enable and configure the AutoThrottle extension (disabled by default)
# See https://docs.scrapy.org/en/latest/topics/autothrottle.html
# AUTOTHROTTLE_ENABLED = True
# The initial download delay
# AUTOTHROTTLE_START_DELAY = 5
# The maximum download delay to be set in case of high latencies
# AUTOTHROTTLE_MAX_DELAY = 60
# The average number of requests Scrapy should be sending in parallel to
# each remote server
# AUTOTHROTTLE_TARGET_CONCURRENCY = 1.0
# Enable showing throttling stats for every response received:
# AUTOTHROTTLE_DEBUG = False

# Enable and configure HTTP caching (disabled by default)
# See https://docs.scrapy.org/en/latest/topics/downloader-middleware.html#httpcache-middleware-settings
# HTTPCACHE_ENABLED = True
# HTTPCACHE_EXPIRATION_SECS = 0
# HTTPCACHE_DIR = "httpcache"
# HTTPCACHE_IGNORE_HTTP_CODES = []
# HTTPCACHE_STORAGE = "scrapy.extensions.httpcache.FilesystemCacheStorage"

# Set settings whose default value is deprecated to a future-proof value
FEED_EXPORT_ENCODING = "utf-8"
LOG_FILE = "spider.log"
