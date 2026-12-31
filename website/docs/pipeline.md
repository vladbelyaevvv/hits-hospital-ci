---
sidebar_position: 2
---
# Как работает CI/CD

После пуша открываем [Actions](https://github.com/vladbelyaevvv/hits-hospital-ci/actions) и выбираем свой коммит. Там видно, какие проверки прошли. Если что-то упало, можно открыть шаг с красным крестиком и посмотреть ошибку.

В рабочих ветках дополнительно запускаются тесты. В master они пропускаются. Внизу страницы запуска можно скачать отчёты и готовую сборку, если она была в этом запуске.

## Как запустить готовый образ

Скачиваем архив hospital и распаковываем в отдельную папку. В ней на Linux выполняем

```bash
sha256sum -c SHA256SUMS
docker load -i hospital.tar
```

Вторая команда покажет имя образа и его версию. Например, если видим `hospital:v1.0.0`, запускаем так

```bash
VERSION=v1.0.0 docker compose up --no-build --wait
```

Для другой сборки подставляем её версию. Сайт будет доступен на http://localhost:8888/.

## Как сделать релиз

После проверки master создаём тег с новым номером версии и отправляем его на GitHub. Например,

```bash
git tag v1.1.0
git push origin v1.1.0
```

GitHub Actions проверит приложение на трёх временных машинах. Если всё прошло, в [Releases](https://github.com/vladbelyaevvv/hits-hospital-ci/releases) появится версия со списком коммитов.

Статусы приходят в [тему на GitHub](https://github.com/vladbelyaevvv/hits-hospital-ci/issues/1). Её номер хранится в переменной `STATUS_ISSUE`. Для отправки в Discord надо добавить адрес вебхука в секрет `DISCORD_WEBHOOK`.
