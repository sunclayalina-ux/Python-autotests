import json
import time
from typing import Optional, Dict, Any
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities
from typing import List, Dict, Any


#class Network:
    #def __init__(self, selenium):
        #self.selenium = selenium
        #self.intercepted_requests = []

    #def intercept_requests(self, url_pattern: str, block: bool = True):
        #script = """
        #function() {
        #const originalOpen = XMLHttpRequest.prototype.open;
        #const originalFetch = window.fetch;
        const interceptedRequests = [];

        XMLHttpRequest.prototype.open = function(method, url, async, user, password) {
        if (url.includes("%URL_PATTERN%")) {
        interceptedRequests.push({
        method: method,
        url: url,
        timestamp: new Date().toISOString()
        });

        if (%BLOCK%) {
        // Блокируем запрос
        console.log('Blocked XHR request to:', url);
        return;
        }
        }
        return originalOpen.apply(this, arguments);
        };

        window.fetch = function() {
        const url = arguments[0];
        if (typeof url === 'string' && url.includes("%URL_PATTERN%")) {
        interceptedRequests.push({
        method: 'fetch',
        url: url,
        timestamp: new Date().toISOString()
        });
        
        if (%BLOCK%) {
        // Блокируем запрос
        console.log('Blocked fetch request to:', url);
        return Promise.reject(new Error('Request blocked'));
        }
        }
        return originalFetch.apply(this, arguments);
        };
        
        window.interceptedRequests = interceptedRequests;
        })();
        """

        script = script.replace("%URL_PATTERN%", url_pattern)
        script = script.replace("%BLOCK%", str(block).lower())
        self.selenium.execute_script(script)

    #def get_intercepted_requests(self):
        try:
            return self.selenium.execute_script("return window.interceptedRequests || [];")
        except:
            return []

    def clear_intercepted_requests(self):
        self.selenium.execute_script("window.interceptedRequests = [];")

    def mock_coupon_api_response(self, selenium, status_code: int = 500):
        script = f"""
        (function() {{
        // Перехватываем запросы к API купонов
        const originalFetch = window.fetch;
        
        window.fetch = function(...args) {{
        const url = args[0];
        
        // Проверяем, это ли запрос к API промокодов
        if (typeof url === 'string' &&
        (url.includes('/coupon/') ||
        url.includes('/apply-coupon') ||
        url.includes('wc-ajax=apply_coupon'))) {{
        
        console.log('Intercepted coupon API request:', url);
        
        // Возвращаем моковый ответ с ошибкой
        return Promise.resolve({{
        ok: {status_code >= 200 and status_code < 300},
        status: {status_code},
        json: () => Promise.resolve({{
        result: 'failure',
        messages: ['Не удалось применить промокод. Пожалуйста, попробуйте позже.']
        }}),
        text: () => Promise.resolve(JSON.stringify({{
        result: 'failure',
        messages: ['Не удалось применить промокод. Пожалуйста, попробуйте позже.']
        }}))
        }});
        }}
        
        return originalFetch.apply(this, args);
        }};
        
        // Также перехватываем XMLHttpRequest
        const originalOpen = XMLHttpRequest.prototype.open;
        const originalSend = XMLHttpRequest.prototype.send;
        
        XMLHttpRequest.prototype.open = function(method, url, async) {{
        if (url && (url.includes('/coupon/') ||
        url.includes('/apply-coupon') ||
        url.includes('wc-ajax=apply_coupon'))) {{
        
        this._isCouponRequest = true;
        this._mockStatusCode = {status_code};
        console.log('Intercepted XHR coupon request:', url);
        }}
        return originalOpen.apply(this, arguments);
        }};
        
        XMLHttpRequest.prototype.send = function(body) {{
        if (this._isCouponRequest) {{
        // Мокаем ответ
        setTimeout(() => {{
        this.status = this._mockStatusCode;
        this.responseText = JSON.stringify({{
        result: 'failure',
        messages: ['Не удалось применить промокод. Пожалуйста, попробуйте позже.']
        }});
        
        if (this.onreadystatechange) {{
        this.readyState = 4;
        this.onreadystatechange();
        }}
        
        if (this.onload) {{
        this.onload();
        }}
        }}, 100);
        return;
        }}
        return originalSend.apply(this, arguments);
        }};
        }})();
        """
        self.selenium.execute_script(script)


    #def setup_driver_for_interception(self, selenium, browser_name: str = "chrome") -> Dict[str, Any]:
        #if browser_name.lower() == "chrome":
            #capabilities = DesiredCapabilities.CHROME.copy()
            #capabilities['goog:loggingPrefs'] = {'performance': 'ALL'}
            #return capabilities
        #elif browser_name.lower() == "firefox":
            #capabilities = DesiredCapabilities.FIREFOX.copy()
            #return capabilities
        #return {}


#Упрощенная версия (если сложная не работает):

class SimpleNetworkInterceptor:

    def __init__(self, selenium: WebDriver):
        self.selenium = selenium

    def block_coupon_requests(self):
        script = """
        // Сохраняем оригинальные методы
        const originalFetch = window.fetch;
        const originalXHROpen = XMLHttpRequest.prototype.open;
        const originalXHRSend = XMLHttpRequest.prototype.send;
        
        // Перехватываем fetch
        window.fetch = function(...args) {
        const url = args[0];
        if (typeof url === 'string') {
        // Блокируем запросы к API купонов
        if (url.includes('coupon') || url.includes('apply-coupon') ||
        url.includes('apply_coupon') || url.includes('discount')) {
        console.log('Blocked coupon API request:', url);
        
        // Возвращаем ошибку
        return Promise.reject(new Error('Coupon API request blocked for testing'));
        }
        }
        return originalFetch.apply(this, args);
        };
        
        // Перехватываем XMLHttpRequest
        XMLHttpRequest.prototype.open = function(...args) {
        const url = args[1];
        if (url && (url.includes('coupon') || url.includes('apply-coupon') ||
        url.includes('apply_coupon') || url.includes('discount'))) {
        console.log('Blocked XHR coupon request:', url);
        // Помечаем для блокировки при send
        this._shouldBlock = true;
        }
        return originalXHROpen.apply(this, args);
        };
        
        XMLHttpRequest.prototype.send = function(...args) {
        if (this._shouldBlock) {
        console.log('Actually blocking XHR coupon request');
        // Вызываем error callback если есть
        if (this.onerror) {
        setTimeout(() => {
        this.onerror(new ProgressEvent('error'));
        }, 100);
        }
        return;
        }
        return originalXHRSend.apply(this, args);
        };
        
        console.log('Coupon request interceptor installed');
        """

        self.selenium.execute_script(script)

    def simulate_server_error(self):
        script = """
        // Перехватываем только запросы промокодов
        const originalFetch = window.fetch;
        
        window.fetch = function(...args) {
        const url = args[0];
        if (typeof url === 'string' &&
        (url.includes('coupon') || url.includes('apply-coupon') ||
        url.includes('apply_coupon'))) {
        
        console.log('Simulating server error for:', url);
        
        // Возвращаем ошибку 500
        return Promise.resolve({
        ok: false,
        status: 500,
        statusText: 'Internal Server Error',
        json: () => Promise.resolve({
        success: false,
        data: {
        message: 'Не удалось применить промокод. Пожалуйста, попробуйте позже.'
        }
        }),
        text: () => Promise.resolve(
        JSON.stringify({
        success: false,
        data: {
        message: 'Не удалось применить промокод. Пожалуйста, попробуйте позже.'
        }
        })
        )
        });
        }
        return originalFetch.apply(this, args);
        };
        """
        self.selenium.execute_script(script)
