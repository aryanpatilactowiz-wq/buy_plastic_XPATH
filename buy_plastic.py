# import json
# import os
# from parsel import Selector

# with open(r"C:\Users\aryan.patil\Desktop\Web Scraping\buy_plastic_XPATH\abs_plastic_sheet.html", encoding="utf-8") as f:
#     html_content = f.read()

# sel = Selector(text=html_content)

# title = sel.xpath("//title/text()").get("").strip()
# price = sel.xpath("//span[@data-product-price-without-tax]/text()").get("").strip()
# SKUs = sel.xpath("//div[@class='productView-info--wrap productView-info--sku']/dd/text()").get("").strip()
# color = sel.xpath("//div[@class='form-option-wrapper']/label/span/text()").get("").strip()
# Thickness = sel.xpath('//div[@class="form-option-wrapper"]/label[@data-product-attribute-value="339"]/span/text()').get("").strip()
# Nominal_Size = sel.xpath('//*[@id="main-content"]/div[1]/div/div[1]/div[2]/section[2]/div[1]/form/div[1]/div[3]/div[1]/label/span/text()').get("").strip()
# overview = sel.xpath('//*[@id="tab-overview"]/div/p[1]/text()').get("").strip()

# other_images = []
# other_images = sel.xpath('//a[@class="productView-thumbnail-link"]/img/@src').getall()


# advantages = []

# # apply for loop to get all the advantages
# advantages = sel.xpath('//*[@id="tab-overview"]/div/ul[1]/li[1]/text()').getall()
# advantages += sel.xpath('//*[@id="tab-overview"]/div/ul[1]/li[2]/text()').getall()
# advantages += sel.xpath('//*[@id="tab-overview"]/div/ul[1]/li[3]/text()').getall()
# advantages += sel.xpath('//*[@id="tab-overview"]/div/ul[1]/li[4]/text()').getall()
# advantages += sel.xpath('//*[@id="tab-overview"]/div/ul[1]/li[5]/text()').getall()
# advantages += sel.xpath('//*[@id="tab-overview"]/div/ul[1]/li[6]/text()').getall()

# applications = []

# # apply for loop to get all the applications
# applications = sel.xpath('//*[@id="tab-overview"]/div/ul[2]/li[1]/text()').getall()
# applications += sel.xpath('//*[@id="tab-overview"]/div/ul[2]/li[2]/text()').getall()
# applications += sel.xpath('//*[@id="tab-overview"]/div/ul[2]/li[3]/text()').getall()
# applications += sel.xpath('//*[@id="tab-overview"]/div/ul[2]/li[4]/text()').getall()
# applications += sel.xpath('//*[@id="tab-overview"]/div/ul[2]/li[5]/text()').getall()
# applications += sel.xpath('//*[@id="tab-overview"]/div/ul[2]/li[6]/text()').getall()

# print(f"Title: {title}")
# print(f"Price: {price}")
# print(f"SKUs: {SKUs}")
# print(f"Color: {color}")
# print(f"Thickness: {Thickness}")
# print(f"Nominal Size: {Nominal_Size}")
# print(f"Overview: {overview}")
# print(f"Other Images: {other_images}")
# print(f"Advantages: {advantages}")


import json
import os
from parsel import Selector

html_path = r"C:\Users\aryan.patil\Desktop\Web Scraping\buy_plastic_XPATH\abs_plastic_sheet.html"
output_path = r"C:\Users\aryan.patil\Desktop\Web Scraping\buy_plastic_XPATH\buy_plastic_output.json"

with open(html_path, encoding="utf-8") as f:
    html_content = f.read()

sel = Selector(text=html_content)

title = sel.xpath("//title/text()").get("").strip()
price = sel.xpath("//span[@data-product-price-without-tax]/text()").get("").strip()
SKUs = sel.xpath("//div[@class='productView-info--wrap productView-info--sku']/dd/text()").get("").strip()
color = sel.xpath("//div[@class='form-option-wrapper']/label/span/text()").get("").strip()
thickness = sel.xpath('//div[@class="form-option-wrapper"]/label[@data-product-attribute-value="339"]/span/text()').get("").strip()
nominal_size = sel.xpath('//*[@id="main-content"]/div[1]/div/div[1]/div[2]/section[2]/div[1]/form/div[1]/div[3]/div[1]/label/span/text()').get("").strip()
overview = sel.xpath('//*[@id="tab-overview"]/div/p[1]/text()').get("").strip()

other_images = sel.xpath('//a[@class="productView-thumbnail-link"]/img/@src').getall()

advantages_raw = sel.xpath('//*[@id="tab-overview"]/div/ul[1]/li/text()').getall()
applications_raw = sel.xpath('//*[@id="tab-overview"]/div/ul[2]/li/text()').getall()

advantages = [item.strip() for item in advantages_raw if item.strip()]
applications = [item.strip() for item in applications_raw if item.strip()]


print(f"Title: {title}")
print(f"Price: {price}")
print(f"SKUs: {SKUs}")
print(f"Color: {color}")
print(f"Thickness: {thickness}")
print(f"Nominal Size: {nominal_size}")
print(f"Overview: {overview}")
print(f"Other Images: {other_images}")
print(f"Advantages: {advantages}")
print(f"Applications: {applications}")


scraped_data = {
    "title": title,
    "price": price,
    "SKUs": SKUs,
    "color": color,
    "thickness": thickness,
    "nominal_size": nominal_size,
    "overview": overview,
    "other_images": other_images,
    "advantages": advantages,
    "applications": applications
}

os.makedirs(os.path.dirname(output_path), exist_ok=True)  
with open(output_path, "w", encoding="utf-8") as json_file:
    json.dump(scraped_data, json_file, indent=4, ensure_ascii=False)

print(f"\n[SUCCESS] JSON file generated at: {output_path}")