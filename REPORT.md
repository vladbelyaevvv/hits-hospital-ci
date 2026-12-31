# Отчёт по CI/CD

Для работы я выбрал GitHub Actions. Взял [python3-app](https://github.com/somnoynadno/hits-docker-practice/tree/61f48dd1603773436704de926f0f13ce511fdefa/python3-app) из задания и добавил Dockerfile и Compose, чтобы приложение и Redis можно было запустить одной командой.

## Проверки

Вынес проверки в [отдельный файл](.github/workflows/checks.yml) и подключил его в [основном пайплайне](.github/workflows/ci.yml). Ruff проверяет код, Bandit ищет возможные проблемы с безопасностью, а Gitleaks проверяет историю коммитов на случайно добавленные секреты.

Написал четыре теста. Проверил, что главная страница открывается, больница добавляется, пустое название не проходит и при повторном запуске база не создаётся заново. Тесты запускаются при пуше во все ветки, кроме master, и в Pull Request.

В [первом запуске](https://github.com/vladbelyaevvv/hits-hospital-ci/actions/runs/52924500244) Ruff нашёл ошибки. Поправил импорты, логирование и тесты. Результаты можно посмотреть в [PR №2](https://github.com/vladbelyaevvv/hits-hospital-ci/pull/2/checks), а отчёт о покрытии скачать из [этого запуска](https://github.com/vladbelyaevvv/hits-hospital-ci/actions/runs/52924935723).

## Сборка и деплой

После проверок собираю Docker-образ. Вместе с ним в архив hospital попадают compose.yaml и файл с контрольной суммой. GitHub хранит архив 7 дней.

Через matrix настроил три одинаковых стенда dev, test и prod. У каждого своя временная виртуальная машина GitHub. Все три скачивают один и тот же образ, проверяют его контрольную сумму, запускают приложение и пробуют добавить больницу. После проверки контейнеры удаляются. Постоянного сервера у меня нет.

[Первый деплой](https://github.com/vladbelyaevvv/hits-hospital-ci/actions/runs/52924674578) упал, потому что запрос ушёл раньше, чем запустился Tornado. Я добавил проверку готовности сайта и `docker compose up --wait`. После этого [все три стенда прошли проверку](https://github.com/vladbelyaevvv/hits-hospital-ci/actions/runs/52924930034).

## Когда всё запускается

Если в существующей ветке поменять только README, образ заново не собирается. Для сборки смотрю изменения в app, compose.yaml и .github/workflows. Деплой запускается из master, веток release/* и по тегам версий. Его можно отключить переменной `DEPLOY_ENABLED=false`. Ещё добавил запуск по понедельникам в 03:17 UTC.

## Результат

Статусы сборки приходят в [GitHub Issues](https://github.com/vladbelyaevvv/hits-hospital-ci/issues/1). Для Discord добавил отправку через вебхук, но сам вебхук не подключал.

Для [релиза v1.0.0](https://github.com/vladbelyaevvv/hits-hospital-ci/releases/tag/v1.0.0) отправил тег. Список изменений GitHub Actions собрал из коммитов через git log. [Документацию](https://vladbelyaevvv.github.io/hits-hospital-ci/) сделал на Docusaurus и выложил на GitHub Pages.
