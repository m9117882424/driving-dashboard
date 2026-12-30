# Разработка и тестирование · Driving Dashboard · События вождения

[Все разделы](../README.md)

Используйте тестовую книгу с двумя событиями разной тяжести. Проверьте parse_excel_bytes, build_vehicle_summary и prepare_dynamic с одной датой и одинаковой группировкой.

### Проверка в Woodpecker

Для проверки документации запустите из корня чистой копии с Git, Bash и Python 3.10+ команду `woodpecker-cli exec --local --backend-engine local --pipeline-event manual docs/05-development/woodpecker.yml`. При обновлении исходников сверяйте также профильные тесты проекта. Проверка документов не обращается к сервисам.

[Валидатор](../05-development/check_docs.py) · [Конфигурация Woodpecker](../05-development/woodpecker.yml)

## Проверить по исходникам

- [dashboard_core.py](../../dashboard_core.py)
