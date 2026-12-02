from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.utils.text import slugify


class Profile(models.Model):
    """Single profile record: who I am. Only the first row is used."""

    full_name = models.CharField("Имя", max_length=120)
    headline = models.CharField("Должность / заголовок", max_length=200)
    location = models.CharField("Локация", max_length=120, blank=True)
    about = models.TextField("О себе (Markdown)", blank=True)
    email = models.EmailField("Email", blank=True)
    phone = models.CharField("Телефон", max_length=40, blank=True)
    telegram = models.CharField("Telegram (username без @)", max_length=64, blank=True)
    github = models.URLField("GitHub", blank=True)
    linkedin = models.URLField("LinkedIn", blank=True)
    avatar = models.ImageField("Фото", upload_to="profile/", blank=True)
    resume_file = models.FileField("Резюме (PDF/DOCX)", upload_to="profile/", blank=True)
    open_to_work = models.BooleanField("Открыт к предложениям", default=True)

    class Meta:
        verbose_name = "Профиль"
        verbose_name_plural = "Профиль"

    def __str__(self):
        return self.full_name


class Skill(models.Model):
    CATEGORY_CHOICES = [
        ("lang", "Языки"),
        ("framework", "Фреймворки"),
        ("infra", "Инфраструктура"),
        ("db", "Базы данных"),
        ("tools", "Инструменты"),
        ("soft", "Soft skills"),
    ]
    name = models.CharField("Навык", max_length=60)
    category = models.CharField("Категория", max_length=20, choices=CATEGORY_CHOICES, default="tools")
    order = models.PositiveIntegerField("Порядок", default=0)

    class Meta:
        ordering = ["category", "order", "name"]
        verbose_name = "Навык"
        verbose_name_plural = "Навыки"

    def __str__(self):
        return self.name


class Experience(models.Model):
    position = models.CharField("Должность", max_length=150)
    company = models.CharField("Компания", max_length=150)
    location = models.CharField("Локация", max_length=120, blank=True)
    start_date = models.DateField("Начало")
    end_date = models.DateField("Окончание", null=True, blank=True, help_text="Пусто = по настоящее время")
    description = models.TextField("Описание (Markdown, можно списком)", blank=True)
    tech = models.CharField("Технологии (через запятую)", max_length=255, blank=True)

    class Meta:
        ordering = ["-start_date"]
        verbose_name = "Опыт работы"
        verbose_name_plural = "Опыт работы"

    def __str__(self):
        return f"{self.position} — {self.company}"

    @property
    def tech_list(self):
        return [t.strip() for t in self.tech.split(",") if t.strip()]


class Education(models.Model):
    institution = models.CharField("Учебное заведение", max_length=200)
    degree = models.CharField("Специальность / степень", max_length=200, blank=True)
    location = models.CharField("Локация", max_length=120, blank=True)
    start_date = models.DateField("Начало")
    end_date = models.DateField("Окончание", null=True, blank=True)
    description = models.TextField("Описание (Markdown)", blank=True)

    class Meta:
        ordering = ["-start_date"]
        verbose_name = "Образование"
        verbose_name_plural = "Образование"

    def __str__(self):
        return self.institution


class SlugMixin(models.Model):
    slug = models.SlugField("URL (slug)", max_length=200, unique=True, blank=True, allow_unicode=True)

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title, allow_unicode=True) or "item"
            slug, n = base, 2
            while type(self).objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug, n = f"{base}-{n}", n + 1
            self.slug = slug
        super().save(*args, **kwargs)


class Project(SlugMixin):
    title = models.CharField("Название", max_length=200)
    summary = models.CharField("Кратко", max_length=300)
    body = models.TextField("Подробно (Markdown): задача → решение → результат", blank=True)
    tech = models.CharField("Технологии (через запятую)", max_length=255, blank=True)
    url = models.URLField("Ссылка на проект", blank=True)
    repo_url = models.URLField("Репозиторий", blank=True)
    cover = models.ImageField("Обложка", upload_to="projects/", blank=True)
    featured = models.BooleanField("Показывать на главной", default=True)
    date = models.DateField("Дата", default=timezone.now)
    order = models.PositiveIntegerField("Порядок", default=0)

    class Meta:
        ordering = ["order", "-date"]
        verbose_name = "Проект"
        verbose_name_plural = "Проекты"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("project_detail", args=[self.slug])

    @property
    def tech_list(self):
        return [t.strip() for t in self.tech.split(",") if t.strip()]


class Achievement(models.Model):
    """Courses, certificates, awards, talks… — anything to add later."""

    KIND_CHOICES = [
        ("course", "Курс"),
        ("certificate", "Сертификат"),
        ("award", "Награда"),
        ("talk", "Выступление"),
        ("opensource", "Open Source"),
        ("other", "Другое"),
    ]
    kind = models.CharField("Тип", max_length=20, choices=KIND_CHOICES, default="course")
    title = models.CharField("Название", max_length=200)
    issuer = models.CharField("Организация / платформа", max_length=150, blank=True)
    date = models.DateField("Дата", default=timezone.now)
    description = models.TextField("Описание (Markdown)", blank=True)
    url = models.URLField("Ссылка (проверка / страница курса)", blank=True)
    credential_id = models.CharField("ID сертификата", max_length=120, blank=True)
    image = models.ImageField("Изображение сертификата", upload_to="achievements/", blank=True)
    file = models.FileField("Файл (PDF)", upload_to="achievements/", blank=True)
    is_published = models.BooleanField("Опубликовано", default=True)

    class Meta:
        ordering = ["-date"]
        verbose_name = "Достижение / курс"
        verbose_name_plural = "Достижения и курсы"

    def __str__(self):
        return self.title


class Tag(models.Model):
    name = models.CharField("Тег", max_length=50, unique=True)
    slug = models.SlugField(max_length=60, unique=True, allow_unicode=True, blank=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Тег"
        verbose_name_plural = "Теги"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name, allow_unicode=True)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class PublishedPostManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_published=True, published_at__lte=timezone.now())


class Post(SlugMixin):
    title = models.CharField("Заголовок", max_length=200)
    excerpt = models.CharField("Анонс", max_length=300, blank=True)
    body = models.TextField("Текст (Markdown)")
    cover = models.ImageField("Обложка", upload_to="posts/", blank=True)
    tags = models.ManyToManyField(Tag, verbose_name="Теги", blank=True, related_name="posts")
    is_published = models.BooleanField("Опубликовано", default=True)
    published_at = models.DateTimeField("Дата публикации", default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    objects = models.Manager()
    published = PublishedPostManager()

    class Meta:
        ordering = ["-published_at"]
        verbose_name = "Пост блога"
        verbose_name_plural = "Блог"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("post_detail", args=[self.slug])

    @property
    def reading_minutes(self):
        return max(1, round(len(self.body.split()) / 200))
