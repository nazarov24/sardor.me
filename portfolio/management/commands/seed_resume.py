from datetime import date

from django.core.management.base import BaseCommand

from portfolio.models import Education, Experience, Profile, Project, Skill


class Command(BaseCommand):
    help = "Load initial resume data (only when the profile is empty). Use --force to reload."

    def add_arguments(self, parser):
        parser.add_argument("--force", action="store_true", help="Delete resume data and load it again")

    def handle(self, *args, force=False, **kwargs):
        if Profile.objects.exists() and not force:
            self.stdout.write("Resume data already present — skipping seed.")
            return
        if force:
            for model in (Profile, Skill, Experience, Education, Project):
                model.objects.all().delete()

        Profile.objects.create(
            full_name="Sardor Abdunazarov",
            headline="Backend Software Engineer",
            location="Tajikistan",
            email="sardor.abdunazarov@inbox.ru",
            about=(
                "Backend-разработчик с опытом построения высоконагруженных систем. "
                "Работаю с PHP/Laravel и Python, проектирую REST API, real-time обмен через WebSocket "
                "и событийную архитектуру на Kafka. Люблю оптимизировать SQL и автоматизировать "
                "процессы с помощью Telegram-ботов."
            ),
        )

        skills = [
            ("PHP", "lang"), ("Python", "lang"),
            ("Laravel", "framework"),
            ("Docker", "infra"), ("Kafka", "infra"), ("WebSocket", "infra"),
            ("SQL", "db"),
            ("Selenium", "tools"), ("Telegram Bot API", "tools"), ("REST API", "tools"),
        ]
        Skill.objects.bulk_create(Skill(name=n, category=c, order=i) for i, (n, c) in enumerate(skills))

        Experience.objects.create(
            position="Backend Developer",
            company="Innovation Oyandasoz",
            location="Tajikistan",
            start_date=date(2024, 12, 1),
            tech="PHP, Laravel, Kafka, WebSocket, SQL",
            description=(
                "- Разрабатываю backend систему для сервиса такси с высокой нагрузкой\n"
                "- Интегрировал WebSocket для real-time обновлений заказов\n"
                "- Работал с Kafka для обработки событий между сервисами\n"
                "- Оптимизировал API и SQL-запросы для повышения производительности"
            ),
        )
        Experience.objects.create(
            position="Backend Developer (Freelance)",
            company="Freelance",
            location="Moscow, Russia",
            start_date=date(2023, 4, 1),
            end_date=date(2024, 11, 30),
            tech="Laravel, Docker, Telegram Bot API",
            description=(
                "- Разрабатывал REST API на Laravel\n"
                "- Работал с Docker и настройкой окружения\n"
                "- Создавал Telegram-ботов для автоматизации процессов\n"
                "- Интегрировал сторонние API (платежи, уведомления)"
            ),
        )

        Education.objects.create(
            institution="Khujand Polytechnic Institute, Technical University",
            location="Tajikistan",
            start_date=date(2019, 9, 1),
            end_date=date(2023, 5, 31),
            description="Основные направления: базы данных, сети, алгоритмы.",
        )

        Project.objects.create(
            title="Telegram Bot (Instagram + Telegram Integration)",
            summary="Двусторонняя коммуникация между Instagram и Telegram",
            tech="Python, Selenium, Telegram Bot API, Spatie Permissions",
            date=date(2024, 1, 1),
            body=(
                "**Задача:** вести переписку из Instagram, не выходя из Telegram.\n\n"
                "- Двусторонняя коммуникация между Instagram и Telegram\n"
                "- Использовал Python, Selenium, Telegram Bot API\n"
                "- Использовал Spatie Permissions"
            ),
        )
        self.stdout.write(self.style.SUCCESS("Resume data loaded."))
