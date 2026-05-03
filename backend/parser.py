import requests
from bs4 import BeautifulSoup
import re
from urllib.parse import urljoin, urlparse
import asyncio
import aiohttp
from typing import Dict, List, Set
import time

class LeadParser:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
        self.timeout = 15

    def clean_phone(self, phone: str) -> str:
        """Оставляет только цифры и приводит к формату 7XXXXXXXXXX"""
        digits = re.sub(r'\D', '', phone)
        if digits.startswith('8') and len(digits) == 11:
            return '7' + digits[1:]
        elif len(digits) == 10:
            return '7' + digits
        elif digits.startswith('7') and len(digits) == 11:
            return digits
        return None

    def find_address_in_text(self, text: str) -> Set[str]:
        """Умный поиск адреса по текстовым блокам"""
        addresses = set()
        lines = re.split(r'\n|\||•', text)

        for line in lines:
            line = line.strip()
            line_lower = line.lower()

            if len(line) > 150 or len(line) < 10:
                continue

            has_street = any(word in line_lower for word in ['ул.', 'улица', 'пр-кт', 'проспект', 'шоссе', 'ш.', 'пер.', 'наб.', 'бульвар'])
            has_city = any(word in line_lower for word in ['г.', 'город', 'д.', 'село', 'пос.', 'обл.'])
            has_number = any(char.isdigit() for char in line)

            if (has_street and has_number) or (has_city and has_street):
                if "допускаются" not in line_lower and "правила" not in line_lower:
                    addresses.add(line)

        return addresses

    def extract_from_soup(self, soup: BeautifulSoup, base_url: str) -> Dict:
        """Достает все лиды из объекта BeautifulSoup"""
        leads = {
            "emails": set(),
            "phones": set(),
            "addresses": set(),
            "socials": set(),
            "contact_links": set()
        }

        # Поиск ссылок
        for a in soup.find_all('a', href=True):
            href = a['href']
            href_lower = href.lower()

            if href_lower.startswith('mailto:'):
                email = href_lower.replace('mailto:', '').strip()
                if '@' in email:
                    leads["emails"].add(email)
            elif href_lower.startswith('tel:'):
                clean_p = self.clean_phone(href_lower)
                if clean_p:
                    leads["phones"].add(clean_p)
            elif any(s in href_lower for s in ['vk.com', 't.me', 'wa.me', 'instagram.com', 'facebook.com', 'twitter.com', 'youtube.com']):
                if 'share' not in href_lower and 'post' not in href_lower:
                    leads["socials"].add(href)
            elif any(keyword in a.get_text().lower() or keyword in href_lower for keyword in ['контакт', 'contact', 'связь', 'contacts']):
                full_url = urljoin(base_url, href)
                if urlparse(full_url).netloc == urlparse(base_url).netloc:
                    leads["contact_links"].add(full_url)

        # Удаляем скрипты и стили
        for s in soup(['script', 'style', 'noscript', 'svg']):
            s.decompose()

        raw_text = soup.get_text(separator=' \n ', strip=True)

        # Поиск email в тексте
        emails_found = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', raw_text)
        leads["emails"].update(emails_found)

        # Поиск телефонов в тексте
        raw_phones = re.findall(r'(?:\+7|8)[\s\-]?\(?\d{3,5}\)?[\s\-]?\d{1,3}[\s\-]?\d{2}[\s\-]?\d{2}', raw_text)
        for rp in raw_phones:
            cp = self.clean_phone(rp)
            if cp:
                leads["phones"].add(cp)

        # Поиск адресов
        leads["addresses"].update(self.find_address_in_text(raw_text))

        return leads

    async def parse_url_async(self, session: aiohttp.ClientSession, url: str) -> Dict:
        """Асинхронный парсинг одного URL"""
        final_leads = {
            "emails": set(),
            "phones": set(),
            "addresses": set(),
            "socials": set()
        }

        try:
            # Парсим главную страницу
            async with session.get(url, headers=self.headers, timeout=self.timeout) as response:
                html = await response.text()
                soup = BeautifulSoup(html, 'html.parser')
                homepage_data = self.extract_from_soup(soup, url)

                for key in final_leads.keys():
                    final_leads[key].update(homepage_data[key])

                # Если нет email или телефона, идем на страницу контактов
                if (not final_leads["emails"] or not final_leads["phones"]) and homepage_data["contact_links"]:
                    contact_url = list(homepage_data["contact_links"])[0]

                    try:
                        async with session.get(contact_url, headers=self.headers, timeout=self.timeout) as contact_response:
                            contact_html = await contact_response.text()
                            contact_soup = BeautifulSoup(contact_html, 'html.parser')
                            contact_data = self.extract_from_soup(contact_soup, contact_url)

                            for key in final_leads.keys():
                                final_leads[key].update(contact_data[key])
                    except:
                        pass

            return {
                "url": url,
                "status": "success",
                "emails": list(final_leads["emails"]),
                "phones": list(final_leads["phones"]),
                "addresses": list(final_leads["addresses"]),
                "socials": list(final_leads["socials"]),
                "timestamp": time.time()
            }

        except asyncio.TimeoutError:
            return {
                "url": url,
                "status": "error",
                "error": "Timeout: сайт не отвечает",
                "timestamp": time.time()
            }
        except Exception as e:
            return {
                "url": url,
                "status": "error",
                "error": str(e),
                "timestamp": time.time()
            }

    async def parse_multiple_urls(self, urls: List[str]) -> List[Dict]:
        """Парсинг нескольких URL асинхронно"""
        async with aiohttp.ClientSession() as session:
            tasks = [self.parse_url_async(session, url) for url in urls]
            results = await asyncio.gather(*tasks)
            return results

    def parse_sync(self, urls: List[str]) -> List[Dict]:
        """Синхронная обертка для асинхронного парсинга"""
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            results = loop.run_until_complete(self.parse_multiple_urls(urls))
            return results
        finally:
            loop.close()
