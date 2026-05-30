import consts as c
from utils import default_to_constant

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service

class DriverManager:
    """
    Opens a new Chrome window and performs all driver actions.

     Attributes:
        driver (WebDriver): Holds current instance of web driver
    """

    def __init__(self):
        self.driver = None

    @default_to_constant({'zoom': 'zoom'})
    def launch_chrome_with_selenium(self, x_start=c.X_START, y_start=c.Y_START, zoom=None, no_overlays=True, show_window=True):
        options = Options()
        self.driver = webdriver.Chrome(options=options)

        if not show_window:
            self.driver.minimize_window()

        self.driver.set_window_size(c.window_width, c.window_height)
        self.driver.get(c.URL.format(zoom=zoom, x=x_start, y=y_start))

        if(no_overlays):
            self.hide_elements(c.OVERLAY_ELEMENTS_CLASSES)
    
    def inject_script(self, script, wait=False):
        self.driver.execute_script(script)

        if wait:
            input("Press Enter to exit and close the browser...")
    
    def poll_for_variables(self, var, *more_vars):
        data = [self.driver.execute_script(f"return window.{var}")]

        for var in more_vars:
            data.append(self.driver.execute_script(f"return window.{var}"))

        return data if more_vars else data[0]
    
    def hide_elements(self, classes_string):
        WebDriverWait(self.driver, 30).until(EC.presence_of_element_located((By.CSS_SELECTOR, classes_string)))
        
        self.driver.execute_script(f"""
                document.querySelectorAll('{classes_string}').forEach(e => e.style.display = 'none');
            """)
        
        self.check_no_overlays_visible()
        
    def check_no_overlays_visible(self):
        detected_visible_overlay_elements = EC.visibility_of_any_elements_located((By.CSS_SELECTOR, c.OVERLAY_ELEMENTS_CLASSES))

        while detected_visible_overlay_elements(self.driver):
            self.driver.execute_script(f"""
                document.querySelectorAll('{c.OVERLAY_ELEMENTS_CLASSES}').forEach(e => e.style.display = 'none');
            """)
            detected_visible_overlay_elements = EC.visibility_of_any_elements_located((By.CSS_SELECTOR, c.OVERLAY_ELEMENTS_CLASSES))


    def get_driver(self):
        return self.driver
    
    def get_map_element(self):
        return self.driver.find_element(By.CLASS_NAME, c.MAP_CONTAINER_CLASSES)
    
    def close_driver(self):
        self.driver.quit()
        self.driver = None


