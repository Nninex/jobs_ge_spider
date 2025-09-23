import requests 
# from pprint import pprint as pp
from bs4 import BeautifulSoup
import json
import csv
import sys
# import typer

'''
TO DO:

1.   
data_format, page_number
saving file with given data_format till given page_number

In terminal
example of run: 
    python3 main.py json 10

    number validation, data conversion csv/json

new branch for new feature and merge to master only when its ready

arguments for CLI 1
data conversion 2

'''


if len(sys.argv)<= 2 or len(sys.argv)>3:
    print(len(sys.argv))
    sys.exit("2 command-line arguments must be provided \n please write a command like: python3 <filename.py> json/scv page_number")
    
# the arguments should be - json/csv and pagenumber 
try:
    int(sys.argv[2])
    page_num = int(sys.argv[2])
except ValueError:
    sys.exit("pagenumber argument must be integer \n please write a command like: python3 <filename.py> json/scv page_number")


# checking page num
if page_num <= 0:
    sys.exit("page number must be positive number. \n please write a command like: python3 <filename.py> json/scv page_number")
elif not(type(page_num) is int):
    sys.exit("page numeber must be integer number. \n please write a command like: python3 <filename.py> json/scv page_number")

def get_top_ge_info(page_num):
    '''
    function gets page number 
    it must return information all pages till given page
    '''
    sites_info = []

    for i in range(1, page_num+1):
        response = requests.get(f'https://top.ge/page/ {i}' )
        soup = BeautifulSoup(response.text, 'html.parser')

        for tbody_tr in soup.select("tbody tr"):
            info_item = {}

            info_item["link"] = tbody_tr.select('a.stie_title')[0].get("href")
            info_item["category"] = tbody_tr.select('a.cat_name_list')[0].text.strip()
            info_item["description"] = tbody_tr.select("td.tr_paddings.desc_pd")[0].text

            views_list = tbody_tr.select("td.number_fr")[0].text.split('\n')
            views = int(views_list[1].replace(',', ''))

            info_item["views"] = views
            text_of_img = tbody_tr.select('a.stie_title')[0].get("onmouseover").split('"')[1]
            info_item["image"] ="top.ge" + text_of_img
            sites_info.append(info_item)
    
    return sites_info

result = get_top_ge_info(page_num)


if sys.argv[1] == 'json':
    try:
        with open("result.json", 'w', encoding='UTF-8') as f:
            json.dump(result, f, ensure_ascii=False)
        print(f'{len(result)} elements are added in the file')
    except IOError as e:
        print(f"An error occurred while writing to the file: {e}")
    except TypeError as e:
        print(f"An error occurred while serializing data: {e}")        
elif sys.argv[1] == 'csv':
    with open("result.csv", "w", newline='', encoding='UTF-8' ) as csvf:
        print(f'{len(result)} elements are added in the file')
        fieldnames = ['link', 'category', 'description', 'views', 'image']
        writer = csv.DictWriter(csvf, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(result)
else:
    sys.exit("file type is not correct, write json or scv. \n please write a command like: python3 <filename.py> json/scv page_number")


# if __name__ == "__main__":
#     typer.run('main.py')
# print(json.dumps(sites_info))
# pp(sites_info)

