# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class ZhilianspiderItem(scrapy.Item):
    # define the fields for your item here like:
    # name = scrapy.Field()
    # 职位名称
    job_name = scrapy.Field()
    # 职位薪资
    job_salary = scrapy.Field()
    # 工作地址
    job_location = scrapy.Field()
    # 工作经验
    job_experience = scrapy.Field()
    # 学历要求
    job_education = scrapy.Field()
    # 职位标签
    job_tags = scrapy.Field()
    # 公司url
    company_href = scrapy.Field()
    # 公司名称
    company_name = scrapy.Field()
    # 公司标签
    company_tag = scrapy.Field()
    # 招聘人员
    company_staff_name = scrapy.Field()
    # 职位详情
    job_detail = scrapy.Field()
