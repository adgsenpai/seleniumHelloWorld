from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import os

# Configure Chrome options for Docker/headless environment
chrome_options = Options()
chrome_options.add_argument('--headless')
chrome_options.add_argument('--no-sandbox')
chrome_options.add_argument('--disable-dev-shm-usage')
chrome_options.add_argument('--disable-gpu')

# Use environment variable for chromedriver path (Docker-friendly)
chromedriver_path = os.getenv('CHROMEDRIVER_PATH', 'chromedriver-win64/chromedriver.exe')
service = Service(executable_path=chromedriver_path)
driver = webdriver.Chrome(service=service, options=chrome_options)

# Use environment variable for URL (Docker-friendly)
url = os.getenv('APP_URL', 'http://localhost:5500/index.html')
driver.get(url)

# select name input name and populate it with Ashlin
name_input = driver.find_element(By.NAME, "name")
name_input.send_keys("Ashlin")


# <div class="space-y-2">                        <div class="flex items-center">                            <input type="radio" id="age18-25" name="age" value="18-25" required                                class="w-4 h-4 text-blue-600 focus:ring-blue-500">                            <label for="age18-25" class="ml-2 text-sm text-gray-700">18-25</label>                        </div>                        <div class="flex items-center">                            <input type="radio" id="age26-35" name="age" value="26-35"                                class="w-4 h-4 text-blue-600 focus:ring-blue-500">                            <label for="age26-35" class="ml-2 text-sm text-gray-700">26-35</label>                        </div>                        <div class="flex items-center">                            <input type="radio" id="age36-50" name="age" value="36-50"                                class="w-4 h-4 text-blue-600 focus:ring-blue-500">                            <label for="age36-50" class="ml-2 text-sm text-gray-700">36-50</label>                        </div>                        <div class="flex items-center">                            <input type="radio" id="age50plus" name="age" value="50+"                                class="w-4 h-4 text-blue-600 focus:ring-blue-500">                            <label for="age50plus" class="ml-2 text-sm text-gray-700">50+</label>                        </div>                    </div>

# select age radio button 18-25
age_radio = driver.find_element(By.ID, "age18-25")
age_radio.click()

# Fill date using JavaScript (most reliable method for date inputs)
driver.execute_script("document.getElementById('date').value = '2002-08-02';")

# email adg@adgstudios.co.za    <!-- Email --><div>            <label for="email" class="block text-sm font-medium text-gray-700 mb-2">Email Address</label>            <input type="email" id="email" name="email" required            class="w-full px-4 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-blue-500 focus:border-blue-500"></div>
email_input = driver.find_element(By.ID, "email")
email_input.send_keys("adg@adgstudios.co.za")

# select checkbox keto <div class="space-y-2">                         <div class="flex items-center">                             <input type="checkbox" id="vegetarian" name="diet" value="Vegetarian"                                 class="w-4 h-4 text-blue-600 rounded focus:ring-blue-500">                             <label for="vegetarian" class="ml-2 text-sm text-gray-700">Vegetarian</label>                         </div>                         <div class="flex items-center">                             <input type="checkbox" id="vegan" name="diet" value="Vegan"                                 class="w-4 h-4 text-blue-600 rounded focus:ring-blue-500">                             <label for="vegan" class="ml-2 text-sm text-gray-700">Vegan</label>                         </div>                         <div class="flex items-center">                             <input type="checkbox" id="glutenFree" name="diet" value="Gluten-Free"                                 class="w-4 h-4 text-blue-600 rounded focus:ring-blue-500">                             <label for="glutenFree" class="ml-2 text-sm text-gray-700">Gluten-Free</label>                         </div>                         <div class="flex items-center">                             <input type="checkbox" id="lactoseFree" name="diet" value="Lactose-Free"                                 class="w-4 h-4 text-blue-600 rounded focus:ring-blue-500">                             <label for="lactoseFree" class="ml-2 text-sm text-gray-700">Lactose-Free</label>                         </div>                         <div class="flex items-center">                             <input type="checkbox" id="keto" name="diet" value="Keto"                                 class="w-4 h-4 text-blue-600 rounded focus:ring-blue-500">                             <label for="keto" class="ml-2 text-sm text-gray-700">Keto</label>                         </div>                     </div> 

keto_checkbox = driver.find_element(By.ID, "keto")
keto_checkbox.click()

# PRESS SUBMIT BUTTON
submit_button = driver.find_element(By.XPATH, "//button[@type='submit']")
submit_button.click()

# FIND formDetails div and print its text content
form_details = driver.find_element(By.ID, "formDetails")
print(form_details.text)

import time 
time.sleep(60)

driver.close()