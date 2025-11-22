import os 
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import base64
import time 


#Setup selenuim

def create_driver():
    option = webdriver.ChromeOptions();
    option.add_argument("--disable-gpu")
    option.add_argument("--no-sandbox")
    option.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=option)

    return driver

#Scroll down to laod more images

def scroll_down(driver , scroll_pause_time = 2 , scroll_limit = 50  ) :
    last_heigt = driver.execute_script("return document.body.scrollHeight")
    for i in range(scroll_limit):
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
        time.sleep(scroll_pause_time)
        new_height  = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_heigt:
            break
        last_heigt = new_height

#   Scrape all images
def scrape_all_images(driver):
    try:
        images = driver.find_elements(By.TAG_NAME, "img")
        images_urls = []
        for img in images:
            images_url = img.get_attribute("src") or img.get_attribute("data-src")
            if images_url and  "data:images/gif" not in images_url:
                width = int(img.get_attribute("width") or 0)
                height = int(img.get_attribute("height") or 0)
                if width >= 100 and height >= 100 :
                    images_urls.append(images_url)
        return images_urls      
    except Exception as e:
        print("error", {e})
        return[]
    
 #save img function

def save_image(image_url , folder_name , file_name, retry_count=3):
    try:
        file_path = os.path.join(folder_name , f"{file_name}.jpg")
        if image_url.startswith("data:image/"):
            header, encoded = image_url.split(',',1)
            image_data = base64.b64decode(encoded)
            with open(file_path , "wb") as f :
                f.write(image_data)
        else:
            for attempt in range(retry_count):
                response = requests.get(image_url , timeout=10)
                if response.status_code == 200:
                    with open(file_path , "wb") as f:
                        f.write(response.content)
                    break
                else:
                    print(f"Failt attempt {attempt + 1} for images : {image_url}" )
                    time.sleep(2)
    except Exception as e:
        print(f"Erro saving image {file_name} : {e}")            

#Main scraping function 
    
def scrap_and_save_images(base_folder , num_images=800):
    folder_path = os.path.join(base_folder , "scraped_plants")
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
    driver = create_driver()
    search_term = "cây cafe"
    driver.get(f"https://www.google.com/search?q={search_term}&tbm=isch")
    time.sleep(10)
    scroll_down(driver)
    image_urls =  scrape_all_images(driver)
    image_urls = image_urls[:num_images]
    for index , image_url in enumerate(image_urls, start=1):
        file_name = f'{search_term}_{index}'
        save_image(image_url, folder_path ,file_name )
        print(f"Finished scraping image {index}")
    driver.quit()
if __name__ == "__main__":
    base_folder = r"D:\destop\VS\py\hello_ds\craw_cafebean_img"
    scrap_and_save_images(base_folder   , num_images=800)



#temp 500 set time

