"""Handbook assertions extracted from project sources."""
from freshness import read, require

RULES = {'api': ('wialon_client.py',
         ['"report/exec_report"', '"report/get_report_status"', '"report/export_result"'],
         'При проверке обмена сопоставьте запуск `report/exec_report`, получение статуса '
         '`report/get_report_status` и выгрузку `report/export_result`.',
         ['README_WIALON.txt']),
 'guides': ('app.py',
            ['period = st.date_input(', 'dynamic_type = st.selectbox('],
            'Сначала задайте диапазон дат, затем выберите тип события в разделе динамики.',
            ['dashboard_core.py', 'localization.py']),
 'ops': ('deploy/driving-dashboard-sync.timer',
         ['OnCalendar=*-*-* 06:10:00'],
         'В файле таймера синхронизации задано ежедневное время `06:10:00`. Сверьте часовой пояс узла и '
         'активное расписание.',
         ['deploy/*.service', 'sync_wialon_once.py'])}


WATCH = {area: [item[0], *item[3]] for area, item in RULES.items()}


def facts():
    blocks = {}
    for area, (path, fragments, paragraph, _) in RULES.items():
        source = read(path)
        for fragment in fragments:
            require(fragment in source, f"{area}: {path} no longer matches {fragment!r}")
        blocks[area] = paragraph
    return blocks
