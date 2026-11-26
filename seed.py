from datetime import date, datetime, timedelta
from models import db, User, Project, Task, TaskDependency, TaskComment, TaskChecklistItem, CalendarEvent


def seed_database():
    if User.query.first() is not None:
        return

    today = date.today()

    # 24 сотрудника для реалистичной картины компании на 20-30 человек
    staff_data = [
        ("admin", "Алексей Соколов", "sokolov@aspro-team.ru", "Директор по ИТ / Админ", "Управление", "admin", "admin123"),
        ("manager", "Елена Морозова", "morozova@aspro-team.ru", "Руководитель проектного офиса", "Управление", "manager", "manager123"),
        ("kuznetsov", "Дмитрий Кузнецов", "kuznetsov@aspro-team.ru", "Тимлид разработки", "Разработка", "manager", "manager123"),
        ("smirnova", "Анна Смирнова", "smirnova@aspro-team.ru", "Арт-директор", "Дизайн и Продукт", "manager", "manager123"),
        ("ivanov", "Иван Иванов", "ivanov@aspro-team.ru", "Senior Python Developer", "Разработка", "employee", "user123"),
        ("petrova", "Мария Петрова", "petrova@aspro-team.ru", "Frontend-разработчик", "Разработка", "employee", "user123"),
        ("volkov", "Сергей Волков", "volkov@aspro-team.ru", "Backend-разработчик", "Разработка", "employee", "user123"),
        ("novikova", "Ольга Новикова", "novikova@aspro-team.ru", "UX/UI Дизайнер", "Дизайн и Продукт", "employee", "user123"),
        ("fedorov", "Артём Фёдоров", "fedorov@aspro-team.ru", "QA-инженер", "Разработка", "employee", "user123"),
        ("mikhailova", "Татьяна Михайлова", "mikhailova@aspro-team.ru", "Системный аналитик", "Дизайн и Продукт", "employee", "user123"),
        ("egorov", "Максим Егоров", "egorov@aspro-team.ru", "DevOps-инженер", "Разработка", "employee", "user123"),
        ("kozlova", "Екатерина Козлова", "kozlova@aspro-team.ru", "Продуктовый дизайнер", "Дизайн и Продукт", "employee", "user123"),
        ("stepanov", "Николай Степанов", "stepanov@aspro-team.ru", "Fullstack-разработчик", "Разработка", "employee", "user123"),
        ("nikolaeva", "Наталья Николаева", "nikolaeva@aspro-team.ru", "Интернет-маркетолог", "Маркетинг и Продажи", "employee", "user123"),
        ("orlov", "Павел Орлов", "orlov@aspro-team.ru", "Аккаунт-менеджер", "Маркетинг и Продажи", "employee", "user123"),
        ("andreeva", "Юлия Андреева", "andreeva@aspro-team.ru", "Контент-менеджер", "Маркетинг и Продажи", "employee", "user123"),
        ("makarov", "Андрей Макаров", "makarov@aspro-team.ru", "Mobile-разработчик", "Разработка", "employee", "user123"),
        ("zaharova", "Светлана Захарова", "zaharova@aspro-team.ru", "Бизнес-аналитик", "Дизайн и Продукт", "employee", "user123"),
        ("zaitsev", "Роман Зайцев", "zaitsev@aspro-team.ru", "Frontend-разработчик", "Разработка", "employee", "user123"),
        ("solovieva", "Виктория Соловьёва", "solovieva@aspro-team.ru", "HR-менеджер", "Управление", "employee", "user123"),
        ("borisov", "Кирилл Борисов", "borisov@aspro-team.ru", "QA Автоматизатор", "Разработка", "employee", "user123"),
        ("koroleva", "Алина Королёва", "koroleva@aspro-team.ru", "Менеджер по продажам", "Маркетинг и Продажи", "employee", "user123"),
        ("gusev", "Денис Гусев", "gusev@aspro-team.ru", "Data-аналитик", "Дизайн и Продукт", "employee", "user123"),
        ("titova", "Ксения Титова", "titova@aspro-team.ru", "Технический писатель", "Дизайн и Продукт", "employee", "user123"),
    ]

    users = {}
    for uname, fname, email, pos, dept, role, pwd in staff_data:
        u = User(
            username=uname,
            full_name=fname,
            email=email,
            position=pos,
            department=dept,
            role=role,
            is_active_user=True,
        )
        u.set_password(pwd)
        db.session.add(u)
        users[uname] = u

    db.session.flush()

    # 5 Проектов
    p1 = Project(
        code="PRJ-101",
        title="Редизайн корпоративного портала B2B",
        description="Полное обновление клиентского личного кабинета, интеграция с ERP и ускорение работы витрины.",
        client_name="ООО «ТехноПром»",
        status="active",
        priority="high",
        start_date=today - timedelta(days=12),
        end_date=today + timedelta(days=25),
        budget=1450000,
        manager_id=users["manager"].id,
        members=[users["manager"], users["kuznetsov"], users["smirnova"], users["ivanov"], users["petrova"], users["novikova"], users["fedorov"]],
    )
    p2 = Project(
        code="PRJ-102",
        title="Мобильное приложение курьерской службы",
        description="Разработка кроссплатформенного приложения с трекингом маршрутов и пуш-уведомлениями.",
        client_name="АО «Быстрая Логистика»",
        status="active",
        priority="high",
        start_date=today - timedelta(days=8),
        end_date=today + timedelta(days=34),
        budget=2100000,
        manager_id=users["kuznetsov"].id,
        members=[users["kuznetsov"], users["makarov"], users["volkov"], users["kozlova"], users["borisov"], users["egorov"]],
    )
    p3 = Project(
        code="PRJ-103",
        title="Внедрение сквозной аналитики и BI",
        description="Сбор данных из CRM, рекламных кабинетов и 1С в единое хранилище с дашбордами.",
        client_name="ГК «Альфа-Ритейл»",
        status="active",
        priority="medium",
        start_date=today - timedelta(days=5),
        end_date=today + timedelta(days=18),
        budget=890000,
        manager_id=users["manager"].id,
        members=[users["manager"], users["gusev"], users["mikhailova"], users["zaharova"], users["stepanov"]],
    )
    p4 = Project(
        code="PRJ-104",
        title="Запуск осенне-зимней маркетинговой кампании",
        description="Подготовка лендингов, медийной рекламы и прогревающих рассылок.",
        client_name="Внутренний проект",
        status="planning",
        priority="medium",
        start_date=today + timedelta(days=1),
        end_date=today + timedelta(days=28),
        budget=540000,
        manager_id=users["smirnova"].id,
        members=[users["smirnova"], users["nikolaeva"], users["andreeva"], users["orlov"], users["koroleva"], users["zaitsev"]],
    )
    p5 = Project(
        code="PRJ-105",
        title="Аудит безопасности и миграция в облако",
        description="Настройка отказоустойчивого кластера, резервного копирования и CI/CD пайплайнов.",
        client_name="Внутренний проект",
        status="completed",
        priority="high",
        start_date=today - timedelta(days=25),
        end_date=today - timedelta(days=2),
        budget=420000,
        manager_id=users["admin"].id,
        members=[users["admin"], users["egorov"], users["volkov"], users["titova"]],
    )

    for p in (p1, p2, p3, p4, p5):
        db.session.add(p)
    db.session.flush()

    # 20 задач с последовательными сроками для наглядных цепочек на диаграмме Ганта
    tasks_seed = [
        ("ux_proto", "Проектирование UX-прототипов личного кабинета", "done", "high", -12, -7, 100, 24, p1, "novikova", "smirnova"),
        ("rest_api", "Разработка REST API для синхронизации заказов", "in_progress", "critical", -6, 1, 70, 32, p1, "ivanov", "kuznetsov"),
        ("html_tpl", "Вёрстка адаптивных шаблонов каталога", "in_progress", "high", -6, 4, 55, 28, p1, "petrova", "kuznetsov"),
        ("pay_gw", "Интеграция с платёжным шлюзом", "review", "high", 2, 7, 90, 20, p1, "stepanov", "manager"),
        ("auto_qa", "Написание автотестов для модуля оплаты", "new", "medium", 8, 14, 10, 16, p1, "fedorov", "manager"),

        ("mob_ui", "Дизайн-система и UI-кит мобильного клиента", "done", "high", -8, -4, 100, 18, p2, "kozlova", "smirnova"),
        ("mob_geo", "Реализация геолокации и карты маршрутов курьера", "in_progress", "critical", -3, 7, 45, 40, p2, "makarov", "kuznetsov"),
        ("mob_stg", "Настройка staging-окружения и Docker-сборок", "done", "medium", -7, -3, 100, 12, p2, "egorov", "admin"),
        ("mob_ws", "Сервис WebSocket-уведомлений о статусе доставки", "in_progress", "high", -2, 8, 40, 24, p2, "volkov", "kuznetsov"),
        ("mob_qa", "Регрессионное тестирование первой сборки", "new", "medium", 9, 18, 0, 20, p2, "borisov", "kuznetsov"),

        ("bi_req", "Сбор требований и карта источников данных", "done", "high", -5, -2, 100, 16, p3, "mikhailova", "manager"),
        ("bi_etl", "ETL-коннекторы для выгрузки данных из CRM", "in_progress", "high", -1, 5, 60, 24, p3, "gusev", "manager"),
        ("bi_ltv", "Построение витрин данных и расчёт LTV/CAC", "new", "medium", 6, 15, 0, 20, p3, "zaharova", "manager"),

        ("mkt_land", "Разработка промо-лендинга акции", "new", "high", 1, 8, 15, 22, p4, "zaitsev", "smirnova"),
        ("mkt_ads", "Подготовка медиаплана и запуск таргета", "new", "medium", 9, 16, 0, 16, p4, "nikolaeva", "smirnova"),
        ("mkt_mail", "Написание серии прогревающих писем и кейсов", "in_progress", "low", -1, 8, 35, 14, p4, "andreeva", "smirnova"),
        ("mkt_sale", "Согласование коммерческих офферов с отделом продаж", "new", "medium", 3, 12, 0, 10, p4, "orlov", "manager"),

        ("sec_load", "Проведение нагрузочного тестирования кластера", "done", "high", -15, -7, 100, 16, p5, "egorov", "admin"),
        ("sec_doc", "Документирование регламентов резервного копирования", "done", "low", -6, -2, 100, 10, p5, "titova", "admin"),
        ("act_ovr", "Просроченная задача: сверка реестра актов с клиентом", "in_progress", "high", -9, -2, 65, 8, p1, "koroleva", "manager"),
    ]

    task_map = {}
    for key, title, status, prio, s_off, d_off, prog, hrs, proj, assignee_u, creator_u in tasks_seed:
        t = Task(
            title=title,
            description=f"Рабочая задача в рамках проекта «{proj.title}». Необходимо соблюдать чек-лист приёмки.",
            status=status,
            priority=prio,
            start_date=today + timedelta(days=s_off),
            due_date=today + timedelta(days=d_off),
            progress=prog,
            estimated_hours=hrs,
            project_id=proj.id,
            assignee_id=users[assignee_u].id,
            creator_id=users[creator_u].id,
        )
        db.session.add(t)
        task_map[key] = t

    db.session.flush()

    # Связи между задачами (из первой вытекает вторая)
    dependencies_seed = [
        ("ux_proto", "rest_api"),
        ("ux_proto", "html_tpl"),
        ("rest_api", "pay_gw"),
        ("pay_gw", "auto_qa"),
        ("mob_ui", "mob_geo"),
        ("mob_stg", "mob_ws"),
        ("mob_geo", "mob_qa"),
        ("mob_ws", "mob_qa"),
        ("bi_req", "bi_etl"),
        ("bi_etl", "bi_ltv"),
        ("mkt_land", "mkt_ads"),
        ("sec_load", "sec_doc"),
    ]
    for pred_key, succ_key in dependencies_seed:
        dep = TaskDependency(
            predecessor_id=task_map[pred_key].id,
            successor_id=task_map[succ_key].id,
            dependency_type="FS",
        )
        db.session.add(dep)

    # События календаря
    events_seed = [
        ("Еженедельная планёрка руководителей", "meeting", 0, 10, 11, "#2563eb", p1.id, "admin"),
        ("Демо-показ личного кабинета заказчику", "milestone", 2, 14, 16, "#7c3aed", p1.id, "manager"),
        ("Релиз MVP мобильного приложения v1.0", "release", 9, 12, 13, "#059669", p2.id, "kuznetsov"),
        ("Дизайн-ревью промо-лендинга", "meeting", 3, 15, 16, "#d97706", p4.id, "smirnova"),
        ("Общий созвон всей команды (24 чел.)", "meeting", 5, 11, 12, "#0284c7", None, "admin"),
        ("Сдача отчёта по сквозной аналитике", "milestone", 15, 16, 17, "#dc2626", p3.id, "manager"),
    ]

    for title, etype, day_off, h_start, h_end, color, pid, creator_u in events_seed:
        dt_base = datetime.combine(today + timedelta(days=day_off), datetime.min.time())
        ev = CalendarEvent(
            title=title,
            description="Запланированное командное мероприятие в CRM.",
            event_type=etype,
            start_datetime=dt_base.replace(hour=h_start),
            end_datetime=dt_base.replace(hour=h_end),
            color=color,
            project_id=pid,
            creator_id=users[creator_u].id,
        )
        db.session.add(ev)


    # Чек-листы и комментарии для демонстрации совместной работы в реальном времени
    checklist_seed = [
        ("rest_api", "Описать OpenAPI-схему эндпоинтов заказов", True),
        ("rest_api", "Реализовать идемпотентную обработку вебхуков ERP", True),
        ("rest_api", "Покрыть интеграционными тестами пагинацию и фильтры", False),
        ("html_tpl", "Адаптировать сетку каталога под планшеты и смартфоны", True),
        ("html_tpl", "Проверить контрастность бейджей и индикаторов прогресса", False),
        ("pay_gw", "Настроить тестовый контур эквайринга", True),
        ("pay_gw", "Проверить возвраты и частичное списание", True),
        ("pay_gw", "Передать стенд в отдел QA", False),
        ("mob_geo", "Подключить фоновый трекинг координат курьера", True),
        ("mob_geo", "Оптимизировать расход батареи при слабом GPS", False),
    ]
    for idx, (tkey, item_title, done_flag) in enumerate(checklist_seed):
        if tkey in task_map:
            db.session.add(
                TaskChecklistItem(
                    task_id=task_map[tkey].id,
                    title=item_title,
                    is_done=done_flag,
                    position=idx,
                )
            )

    comments_seed = [
        ("rest_api", "kuznetsov", "Схему авторизации согласовали с архитектором, можно вливать в staging."),
        ("rest_api", "ivanov", "Принято! Завершаю обработку таймаутов ERP и передаю на ревью."),
        ("pay_gw", "stepanov", "Тестовые платежи проходят стабильно, жду финальную проверку от QA."),
        ("mob_geo", "makarov", "Добавил буферизацию координат при потере сети в тоннелях."),
    ]
    for tkey, author_u, text in comments_seed:
        if tkey in task_map and author_u in users:
            db.session.add(
                TaskComment(
                    task_id=task_map[tkey].id,
                    author_id=users[author_u].id,
                    body=text,
                )
            )

    db.session.commit()
