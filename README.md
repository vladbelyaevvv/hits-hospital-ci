# Практика по CI/CD

Для практики я взял [проект на Python](https://github.com/somnoynadno/hits-docker-practice/tree/61f48dd1603773436704de926f0f13ce511fdefa/python3-app) из задания. Это небольшой сайт, где можно добавлять больницы, врачей и пациентов. Сервер работает на Tornado, данные хранятся в Redis.

## Как запустить

Из папки с проектом запускаем команду

```sh
docker compose up --build --wait
```

Открываем http://localhost:8888/. Для проверки лучше придумать данные, потому что на сайте нет авторизации.

Чтобы остановить приложение, достаточно `docker compose down`.

## Как проверить код

Я использовал Python 3.13. Из корня проекта можно запустить тесты и проверки так

```sh
python -m pip install -r app/requirements.txt ruff bandit
python -m unittest discover -s app -v
ruff check app
bandit -r app
```

Для тестов отдельно запускать Redis не нужно. Вместо него используется Mock.

В [отчёте](REPORT.md) я описал, как настроил GitHub Actions и какие ошибки пришлось исправить. Ещё есть [документация на GitHub Pages](https://vladbelyaevvv.github.io/hits-hospital-ci/).
