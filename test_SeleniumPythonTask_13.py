from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.common.action_chains import ActionChains
driver = webdriver.Chrome()
driver.maximize_window()

#Finding Source and Target correctly and performing drag and drop
def test_drag_drop_Positive():
    driver.get("https://jqueryui.com/droppable/")
    actions = ActionChains(driver)  #here using ActionChains to do multiple tasks at a time

    iframe = driver.find_element(By.TAG_NAME, "iframe") #since Source and targe elements are under the iframe
    #variable has been created and switched to that
    driver.switch_to.frame(iframe)

    source = driver.find_element(By.ID, "draggable")  #finding element to drag
    target = driver.find_element(By.ID, "droppable")    #finding element to drop

    actions.drag_and_drop(source, target).perform()     #using actions and perform() we are asking to do drag and drop
    time.sleep(5)
    driver.quit()

#Drag and drop are under iframe, here we are not finding the iframe and it is trying to find elements outside iframe
def test_drag_drop_Negative1():
    driver.get("https://jqueryui.com/droppable/")
    actions = ActionChains(driver)

    source = driver.find_element(By.ID, "draggable")
    target = driver.find_element(By.ID, "droppable")

    actions.drag_and_drop(source, target).perform()
    time.sleep(5)
    driver.quit()

#inside the correct iframe finding droppable element with incorrect element name
def test_drag_drop_Negative2():
    driver.get("https://jqueryui.com/droppable/")
    actions = ActionChains(driver)

    iframe = driver.find_element(By.TAG_NAME, "iframe")
    driver.switch_to.frame(iframe)

    source = driver.find_element(By.ID, "draggable")
    target = driver.find_element(By.ID, "droppable123")  #incorrect element name

    actions.drag_and_drop(source, target).perform()
    time.sleep(5)
    driver.quit()




