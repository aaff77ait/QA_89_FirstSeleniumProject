from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
try: # if the code fails, browser will close anyway

    # open site
    driver.get("https://telranedu.pages.dev/login")
    # driver.get("https://icarro-v1.netlify.app/login")

    # by tag name
    # ищет по имени HTML-тега
    div = driver.find_element(By.TAG_NAME, "div")
    div_1 = driver.find_element(By.CSS_SELECTOR, "div")
    div_2 = driver.find_element(By.XPATH, "//div")
    div_3 = driver.find_elements(By.XPATH, "//div")
    print(len(div_3))
    print(div_3[0])

    h1 = driver.find_element(By.TAG_NAME, "h1")
    h1_1 = driver.find_element(By.CSS_SELECTOR, "h1")
    h1_2 = driver.find_element(By.XPATH, "//h1")

    input_box = driver.find_element(By.TAG_NAME, "input")
    input_box_1 = driver.find_element(By.CSS_SELECTOR, "input")
    input_box_2 = driver.find_element(By.XPATH, "//input")

    a_list = driver.find_elements(By.TAG_NAME, "a")
    a_1 = driver.find_elements(By.CSS_SELECTOR, "a")
    a_2 = driver.find_elements(By.CSS_SELECTOR, "//a")
    print(len(a_list))

    # by class (with dot for CSS SELECTOR)
    container = driver.find_element(By.CLASS_NAME, "container")
    container_1 = driver.find_element(By.CSS_SELECTOR, ".container")
    container_2 = driver.find_element(By.XPATH, "//div[@class='container']")

    navbar = driver.find_element(By.CLASS_NAME, "navbar-component_nav__1X_4m")
    navbar_1 = driver.find_element(By.CSS_SELECTOR, ".navbar-component_nav__1X_4m")
    navbar_2 = driver.find_element(By.XPATH, "//*[@class='navbar-component_nav__1X_4m']")

    form = driver.find_element(By.CLASS_NAME, "login_login__3EHKB")
    form_1 = driver.find_element(By.CSS_SELECTOR, ".login_login__3EHKB")
    form_2 = driver.find_element(By.XPATH, "//*[@class='login_login__3EHKB']")

    # by id (with # for CSS SELECTOR)
    root = driver.find_element(By.ID, "root")
    root_1 = driver.find_element(By.CSS_SELECTOR, "#root")
    root_1_xpath = driver.find_element(By.XPATH, "//*[@id='root']")

    # bi ID list
    root_2 = driver.find_elements(By.ID, "root")
    print(len(root_2))
    root_3 = driver.find_elements(By.CSS_SELECTOR, "#root")

    print(len(root_3))

    # ++ href / style

    # by attribute[] - e.g. placeholder
    name_input = driver.find_element(By.CSS_SELECTOR, "[placeholder='Email']")
    home = driver.find_element(By.CSS_SELECTOR, "[href='/home']")
    home_1 = driver.find_element(By.XPATH, "//*[@href='/home']")

    print(home)
    name_input_2 = driver.find_element(By.CSS_SELECTOR,"input[name='email']")
    name_input_3 = driver.find_element(By.XPATH,"//*[@placeholder='Email']")


    # by tag AND attribute
    name_input_3 = driver.find_element(By.XPATH, "//input[@name='email']")

    # by Name
    name_input_1 = driver.find_element(By.NAME, "email")
    # by text --- only XPATH
    login_button = driver.find_element(By.XPATH, "//*[text()='Login']")


    # Search by part-text --- class="login_login__3EHKB"
    # starts with - [class^='login']
    starts = driver.find_element(By.CSS_SELECTOR, "[class^='login']")

    # ends with - [class$='B']
    ends = driver.find_element(By.CSS_SELECTOR, "[class$='B']")

    # contains -> *
    contains = driver.find_element(By.CSS_SELECTOR, "[class*='3']")

    input("Press [Enter] to close browser ")

finally:
    driver.quit()
    # .quit() - closes all tabs + browser
    # .close() - closes only the last tab + browser

