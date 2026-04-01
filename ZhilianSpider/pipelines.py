# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
import csv


class ZhilianspiderPipeline:
    def open_spider(self, spider):
        self.fp = open('job.csv', 'w', encoding='utf-8-sig', newline='')
        self.writer = csv.DictWriter(self.fp, fieldnames=[
            'job_name', 'job_salary', 'job_location', 'job_experience',
            'job_education', 'job_tags', 'company_href', 'company_name',
            'company_tag', 'company_staff_name', 'job_detail'
        ])
        self.writer.writeheader()
    # def open_spider(self, spider):
    #     self.fp = open('job.csv', 'w', encoding='utf-8')

    # item就是yield后面的对象
    def process_item(self, item, spider):
        self.writer.writerow(dict(item))
        return item

    def close_spider(self, spider):
        self.fp.close()

# class ZhilianSpiderPipeline_company:
#     def process_item(self, item, spider):
#         return item