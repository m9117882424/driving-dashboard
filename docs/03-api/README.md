# API и интеграции · Driving Dashboard · События вождения

[Все разделы](../README.md)

Контракт обмена включает лист отчёта, дату, машину и тип события. Для связи с Wialon используется идентификатор объекта. Перед импортом сравните название листа и формат даты.

## Проверить по исходникам

- [wialon_client.py](../../wialon_client.py)
- [README_WIALON.txt](../../README_WIALON.txt)

<!-- tsm:facts:start -->
При проверке обмена сопоставьте запуск `report/exec_report`, получение статуса `report/get_report_status` и выгрузку `report/export_result`.
<!-- tsm:facts:end -->
