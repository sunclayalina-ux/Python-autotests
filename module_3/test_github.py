from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By

class Testinput:
	def test_send_keys(self, set_up_browser):
		driver = set_up_browser
		driver.get("https://github.com/microsoft/vscode/issues")
		driver.find_element(By.CLASS_NAME, 'FormControl-label sr-only').send_keys('in:title bug')
		pass

