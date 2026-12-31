---
sidebar_position: 2
---
# Сборка и выпуск

В рабочей ветке измените приложение и отправьте коммит. В Checks откройте результаты Ruff, Bandit и Gitleaks. В сводке unit доступны данные покрытия. Для локальной проверки установите зависимости из app/requirements.txt и запустите `python -m unittest discover -s app -v`.

## Проверка артефакта

Скачайте архив hospital из Actions и распакуйте в пустой каталог. На Linux с Docker выполните

```bash
sha256sum -c SHA256SUMS
docker load -i hospital.tar
export VERSION=$(docker image ls hospital --format '{{.Tag}}' | head -1)
docker compose up --no-build -d
```

Если найдено несколько тегов, используйте значение из вывода docker load.

## Релиз

После успешной проверки master отправьте новый тег вида `v1.2.3`. Три временные машины загрузят один образ и проверят HTTP и запись в Redis. После успеха GitHub Release получит список коммитов с предыдущего тега. При ошибке откройте [журнал запусков](https://github.com/vladbelyaevvv/hits-hospital-ci/actions) и найдите первый красный шаг.

## Управление

Переменная Actions `DEPLOY_ENABLED=false` отключает развёртывание и зависимый релиз. Еженедельная проверка стартует по понедельникам в 03:17 UTC. Для дополнительного канала уведомлений сохраните адрес Discord в секрете `DISCORD_WEBHOOK`.
