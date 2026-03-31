import scrapy
import json

from ZhilianSpider.items import ZhilianspiderItem


class ZhilianSpider(scrapy.Spider):
    name = "zhilian"
    allowed_domains = ["www.zhaopin.com"]
    start_urls = ["https://www.zhaopin.com/sou/jl763/kw01800U80EG06G03F01N0/p1"]
    def parse(self, response):
        # 同时获取职位信息和公司信息
        # 假设职位和公司是一一对应的，按顺序匹配
        job_lists = response.xpath('//div[@class="jobinfo"]')
        company_lists = response.xpath('//div[@class="companyinfo"]')

        min_length = min(len(job_lists), len(company_lists))
        
        for i in range(min_length):
            job_list = job_lists[i]
            company_list = company_lists[i]
            
            # 职位信息
            job_name = job_list.xpath('.//a/text()').extract_first()
            job_salary = job_list.xpath('.//p/text()').extract_first()
            job_location = job_list.xpath('.//span/text()').extract_first()
            job_experience = job_list.xpath('.//div[@class="jobinfo__other-info-item"][2]/text()').extract_first()
            job_education = job_list.xpath('.//div[@class="jobinfo__other-info-item"][3]/text()').extract_first()
            job_tags = job_list.xpath(".//div[@class='jobinfo__tag']//div/text()").extract()
            # 公司信息
            company_href = company_list.xpath('.//div/a/@href').extract_first()
            company_name = company_list.xpath('.//div/a/text()').extract_first()
            company_employ_tag = company_list.xpath(".//div[@class='companyinfo__employ-tag']/text()").extract_first()
            company_tag_list = company_list.xpath(".//div[@class='joblist-box__item-tag']/text()").extract()
            company_tags = ' | '.join([tag.strip() for tag in company_tag_list if tag.strip()])
            if company_employ_tag:
                company_tags = company_tags + ' | ' + company_employ_tag
            company_staff_name = company_list.xpath(".//div[@class='companyinfo__staff-name']/text()").extract_first()
            
            # 将爬取的数据放到jobInfo中
            jobInfo = ZhilianspiderItem(
                job_name=job_name, 
                job_salary=job_salary, 
                job_location=job_location, 
                job_experience=job_experience, 
                job_education=job_education, 
                job_tags=job_tags,
                company_href=company_href,
                company_name=company_name,
                company_tag=company_tags,
                company_staff_name=company_staff_name
            )
            # 获取一个jobInfo就交给pipeline处理
            yield jobInfo