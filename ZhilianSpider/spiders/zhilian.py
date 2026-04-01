import scrapy
import json

from ZhilianSpider.items import ZhilianspiderItem


class ZhilianSpider(scrapy.Spider):
    name = "zhilian"
    allowed_domains = ["www.zhaopin.com"]
    start_urls = ["https://www.zhaopin.com/sou/jl763/kw01800U80EG06G03F01N0/p1"]
    base_url = 'https://www.zhaopin.com/sou/jl763/kw01800U80EG06G03F01N0/p'
    page = 1
    # https://www.zhaopin.com/sou/jl763/kw01800U80EG06G03F01N0/p1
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
            company_staff_name=company_staff_name,
        )
            yield jobInfo
        if self.page < 20:
            self.page += 1
            url = self.base_url + str(self.page)
            yield scrapy.Request(
                url=url,
                callback=self.parse, # 指定用哪个函数处理子页面 def parse(self, response):
            )
    #         base_data = {
    #             "job_name": job_name,
    #             "job_salary": job_salary,
    #             "job_location": job_location,
    #             "job_experience": job_experience,
    #             "job_education": job_education,
    #             "job_tags": job_tags,
    #             "company_href": company_href,
    #             "company_name": company_name,
    #             "company_tag": company_tags,
    #             "company_staff_name": company_staff_name,
    #         }
    #         # 将爬取的数据放到jobInfo中
    #         yield scrapy.Request(
    #             url=company_href,
    #             # callback=self.parse_company：指定用哪个函数处理子页面
    #             callback=self.parse_company,
    #             # dont_filter=True,
    #             meta={"base_data": base_data} # 传递基础数据到子解析函数
    #         )
            
    # def parse_company(self, response):
    #     base_data = response.meta.get["base_data",{}]
    #     # 从公司详情页中提取更多信息
    #     job_detail = response.xpath('//div[@class="describtion-card__detail-content"]/text()').extract()
    #     job_detail = '\n'.join([item.strip() for item in job_detail_list if item.strip()])  # 清理空字符并拼接
    #     # 4. 构建完整Item并赋值job_detail
    #     jobInfo = ZhilianspiderItem(
    #         job_name=base_data.get('job_name'),
    #         job_salary=base_data.get('job_salary'),
    #         job_location=base_data.get('job_location'),
    #         job_experience=base_data.get('job_experience'),
    #         job_education=base_data.get('job_education'),
    #         job_tags=base_data.get('job_tags'),
    #         company_href=base_data.get('company_href'),
    #         company_name=base_data.get('company_name'),
    #         company_tag=base_data.get('company_tag'),
    #         company_staff_name=base_data.get('company_staff_name'),
    #         job_detail=job_detail  # 赋值解析后的详情数据
    #     )
    #     yield jobInfo
        
