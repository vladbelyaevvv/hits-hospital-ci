# Запуск без Docker

Нужны Python и запущенный Redis. В папке app выполняем

```sh
python -m pip install -r requirements.txt
python main.py
```

Сайт откроется по адресу http://localhost:8888/.

По умолчанию приложение ищет Redis на localhost, порт 6379. Если Redis запущен на другом компьютере или порту, нужно задать переменные `REDIS_HOST` и `REDIS_PORT`.

Как запустить всё сразу через Docker, написал в [основном README](../README.md).
