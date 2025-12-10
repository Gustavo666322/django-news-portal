import os
import django
import sys

# Настраиваем Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'news_portal.settings')
django.setup()

# Теперь импортируем модели
from django.contrib.auth.models import User
from news.models import Author, Category, Post, PostCategory, Comment


def run_commands():
    print("=" * 50)
    print("НАЧАЛО ВЫПОЛНЕНИЯ КОМАНД DJANGO SHELL")
    print("=" * 50)

    # === 1. Создание пользователей ===
    print("\n1. Создание пользователей...")
    user1 = User.objects.create_user(
        username='ivan_ivanov',
        password='password123',
        email='ivan@example.com'
    )
    user2 = User.objects.create_user(
        username='petr_petrov',
        password='password456',
        email='petr@example.com'
    )
    print(f"   Созданы пользователи: {user1.username}, {user2.username}")

    # === 2. Создание авторов ===
    print("\n2. Создание авторов...")
    author1 = Author.objects.create(user=user1)
    author2 = Author.objects.create(user=user2)
    print(f"   Созданы авторы: {author1.user.username}, {author2.user.username}")

    # === 3. Добавление категорий ===
    print("\n3. Добавление категорий...")
    categories_data = ['Политика', 'Спорт', 'Образование', 'Технологии']
    categories = []
    for cat_name in categories_data:
        category = Category.objects.create(name=cat_name)
        categories.append(category)
        print(f"   Создана категория: {cat_name}")

    # === 4. Создание статей и новостей ===
    print("\n4. Создание статей и новостей...")

    # Статья 1
    post1 = Post.objects.create(
        author=author1,
        post_type=Post.ARTICLE,
        title='Новая политическая реформа',
        text='''В правительстве рассматривается новая политическая реформа, 
        которая может изменить структуру государственного управления. 
        Эксперты считают, что это приведет к повышению эффективности работы 
        государственных органов и улучшению качества услуг для граждан.'''
    )

    # Привязка категорий к статье 1
    PostCategory.objects.create(post=post1, category=categories[0])  # Политика
    PostCategory.objects.create(post=post1, category=categories[2])  # Образование
    print(f"   Создана статья: '{post1.title}' с 2 категориями")

    # Статья 2
    post2 = Post.objects.create(
        author=author2,
        post_type=Post.ARTICLE,
        title='Инновации в образовании',
        text='''Современные технологии меняют подход к образованию. 
        Виртуальная реальность, искусственный интеллект и онлайн-платформы 
        становятся неотъемлемой частью учебного процесса.'''
    )

    # Привязка категорий к статье 2
    PostCategory.objects.create(post=post2, category=categories[2])  # Образование
    PostCategory.objects.create(post=post2, category=categories[3])  # Технологии
    print(f"   Создана статья: '{post2.title}' с 2 категориями")

    # Новость
    post3 = Post.objects.create(
        author=author1,
        post_type=Post.NEWS,
        title='Победа национальной сборной',
        text='''Национальная сборная одержала впечатляющую победу в чемпионате мира. 
        Матч завершился со счетом 3:1 в пользу нашей команды. 
        Болельщики ликовали на трибунах.'''
    )

    # Привязка категорий к новости
    PostCategory.objects.create(post=post3, category=categories[1])  # Спорт
    print(f"   Создана новость: '{post3.title}' с 1 категорией")

    # === 5. Создание комментариев ===
    print("\n5. Создание комментариев...")

    comment1 = Comment.objects.create(
        post=post1,
        user=user2,
        text='Интересная статья, но хотелось бы больше деталей о финансировании реформы.'
    )

    comment2 = Comment.objects.create(
        post=post1,
        user=user1,
        text='Согласен с автором, реформа действительно необходима.'
    )

    comment3 = Comment.objects.create(
        post=post2,
        user=user1,
        text='Технологии действительно меняют образование к лучшему!'
    )

    comment4 = Comment.objects.create(
        post=post3,
        user=user2,
        text='Отличная победа! Горжусь нашей сборной!'
    )

    print(f"   Создано 4 комментария")

    # === 6. Корректировка рейтингов ===
    print("\n6. Корректировка рейтингов...")

    # Лайки/дислайки для статей
    post1.like()  # +1
    post1.like()  # +1
    post1.like()  # +1
    post1.dislike()  # -1
    print(f"   Статья '{post1.title[:20]}...': рейтинг = {post1.rating}")

    post2.like()  # +1
    post2.like()  # +1
    post2.like()  # +1
    post2.like()  # +1
    print(f"   Статья '{post2.title[:20]}...': рейтинг = {post2.rating}")

    post3.like()  # +1
    post3.dislike()  # -1
    post3.dislike()  # -1
    print(f"   Новость '{post3.title[:20]}...': рейтинг = {post3.rating}")

    # Лайки/дислайки для комментариев
    comment1.like()  # +1
    comment1.like()  # +1
    comment1.dislike()  # -1

    comment2.like()  # +1

    comment3.like()  # +1
    comment3.like()  # +1
    comment3.like()  # +1

    comment4.dislike()  # -1

    # === 7. Обновление рейтингов авторов ===
    print("\n7. Обновление рейтингов авторов...")
    author1.update_rating()
    author2.update_rating()
    print(f"   Автор {author1.user.username}: рейтинг = {author1.rating}")
    print(f"   Автор {author2.user.username}: рейтинг = {author2.rating}")

    # === 8. Вывод лучшего пользователя ===
    print("\n" + "=" * 50)
    print("РЕЗУЛЬТАТЫ:")
    print("=" * 50)

    best_author = Author.objects.order_by('-rating').first()
    print(f"\n8. Лучший пользователь: {best_author.user.username}")
    print(f"   Рейтинг: {best_author.rating}")

    # === 9. Вывод лучшей статьи ===
    best_post = Post.objects.order_by('-rating').first()
    print(f"\n9. Лучшая статья/новость:")
    print(f"   Дата: {best_post.created_at}")
    print(f"   Автор: {best_post.author.user.username}")
    print(f"   Рейтинг: {best_post.rating}")
    print(f"   Заголовок: {best_post.title}")
    print(f"   Превью: {best_post.preview()}")

    # === 10. Вывод всех комментариев к лучшей статье ===
    print(f"\n10. Комментарии к лучшей статье:")
    comments = Comment.objects.filter(post=best_post)
    for i, comment in enumerate(comments, 1):
        print(f"\n   Комментарий {i}:")
        print(f"   Дата: {comment.created_at}")
        print(f"   Пользователь: {comment.user.username}")
        print(f"   Рейтинг: {comment.rating}")
        print(f"   Текст: {comment.text[:100]}...")

    print("\n" + "=" * 50)
    print("ВСЕ КОМАНДЫ ВЫПОЛНЕНЫ УСПЕШНО!")
    print("=" * 50)


if __name__ == "__main__":
    run_commands()