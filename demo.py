"""
Демонстрационный скрипт для тестирования Lead Parser Pro
Показывает все возможности парсера через Python API
"""

import requests
import json
from datetime import datetime
import sys
import io

# Исправление кодировки для Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

API_URL = "http://localhost:5000"

def test_parser():
    """Тестирование парсера с несколькими URL"""

    print("=" * 70)
    print("🚀 LEAD PARSER PRO - DEMO SCRIPT")
    print("=" * 70)
    print()

    # Список URL для тестирования
    test_urls = [
        "http://aqua.piterland.ru/",
        "https://water-land.ru/"
    ]

    print(f"📋 Тестируем {len(test_urls)} URL:")
    for url in test_urls:
        print(f"   • {url}")
    print()

    # Отправляем запрос на парсинг
    print("⏳ Отправка запроса на парсинг...")

    try:
        response = requests.post(
            f"{API_URL}/api/parse",
            json={"urls": test_urls},
            timeout=60
        )

        if response.status_code == 200:
            data = response.json()
            print("✅ Парсинг завершен успешно!\n")

            # Выводим результаты
            for idx, result in enumerate(data['results'], 1):
                print(f"\n{'=' * 70}")
                print(f"📊 РЕЗУЛЬТАТ #{idx}: {result['url']}")
                print(f"{'=' * 70}")

                if result['status'] == 'success':
                    print(f"\n📧 Email адреса ({len(result['emails'])}):")
                    if result['emails']:
                        for email in result['emails']:
                            print(f"   ✉️  {email}")
                    else:
                        print("   ❌ Не найдено")

                    print(f"\n☎️  Телефоны ({len(result['phones'])}):")
                    if result['phones']:
                        for phone in result['phones']:
                            print(f"   📞 +{phone}")
                    else:
                        print("   ❌ Не найдено")

                    print(f"\n📍 Адреса ({len(result['addresses'])}):")
                    if result['addresses']:
                        for address in result['addresses']:
                            print(f"   🏢 {address}")
                    else:
                        print("   ❌ Не найдено")

                    print(f"\n🔗 Соцсети ({len(result['socials'])}):")
                    if result['socials']:
                        for social in result['socials']:
                            print(f"   🌐 {social}")
                    else:
                        print("   ❌ Не найдено")

                    # Подсчет общего количества лидов
                    total_leads = (
                        len(result['emails']) +
                        len(result['phones']) +
                        len(result['addresses']) +
                        len(result['socials'])
                    )
                    print(f"\n💎 Всего найдено лидов: {total_leads}")

                else:
                    print(f"\n❌ Ошибка: {result.get('error', 'Неизвестная ошибка')}")

            # Общая статистика
            print(f"\n\n{'=' * 70}")
            print("📈 ОБЩАЯ СТАТИСТИКА")
            print(f"{'=' * 70}")

            total_emails = sum(len(r.get('emails', [])) for r in data['results'])
            total_phones = sum(len(r.get('phones', [])) for r in data['results'])
            total_addresses = sum(len(r.get('addresses', [])) for r in data['results'])
            total_socials = sum(len(r.get('socials', [])) for r in data['results'])

            print(f"📧 Всего email: {total_emails}")
            print(f"☎️  Всего телефонов: {total_phones}")
            print(f"📍 Всего адресов: {total_addresses}")
            print(f"🔗 Всего соцсетей: {total_socials}")
            print(f"💎 ИТОГО ЛИДОВ: {total_emails + total_phones + total_addresses + total_socials}")

            # Сохранение результатов
            filename = f"results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)

            print(f"\n💾 Результаты сохранены в файл: {filename}")

        else:
            print(f"❌ Ошибка: HTTP {response.status_code}")
            print(response.text)

    except requests.exceptions.ConnectionError:
        print("❌ Ошибка: Не удается подключиться к серверу")
        print("   Убедитесь, что сервер запущен (python backend/app.py)")
    except requests.exceptions.Timeout:
        print("❌ Ошибка: Превышено время ожидания")
    except Exception as e:
        print(f"❌ Ошибка: {str(e)}")

    print(f"\n{'=' * 70}")
    print("✨ Демонстрация завершена!")
    print(f"{'=' * 70}\n")


if __name__ == "__main__":
    test_parser()
