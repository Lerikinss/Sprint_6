Sprint 6: автотесты для Яндекс.Самоката: https://qa-scooter.praktikum-services.ru/ 

Что проверяем:
FAQ: восемь вопросов, ответ раскрывается;
заказ: два набора данных, обе кнопки «Заказать»;
логотипы: Самокат ведёт на главную, Яндекс — в Дзен в новом окне.

Структура проекта - pages/, tests/, conftest.py, allure_results.

Запуск:
pip install -r requirements.txt
python3 -m pytest tests --alluredir=allure_results
allure serve allure_results