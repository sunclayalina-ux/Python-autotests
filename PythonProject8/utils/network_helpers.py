import json
import time
from typing import Optional, Dict, Any, List
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities


class SimpleNetworkInterceptor:
    def __init__(self, selenium: WebDriver):
        self.selenium = selenium

    def simulate_server_error(self):
        script = """
        // Перехватываем только запросы промокодов
        const originalFetch = window.fetch;
        
        window.fetch = function(...args) {
        const url = args[0];
        if (typeof url === 'string' &&
        (url.includes('coupon') ||
        url.includes('apply_coupon') ||
        url.includes('wc-ajax'))) {
        
        console.log('[INTERCEPTOR] Simulating server error for coupon request');
        
        // Симулируем ошибку 500
        return Promise.resolve({
        ok: false,
        status: 500,
        statusText: 'Internal Server Error',
        json: () => Promise.resolve({
        success: false,
        data: { message: 'Server error' }
        })
        });
        }
        return originalFetch.apply(this, args);
        };
        """
        self.selenium.execute_script(script)
