from http import HTTPStatus

import pytest


@pytest.mark.django_db
def test_deleted_category_does_not_break_author_pages(
    mixer,
    published_category,
    user,
    user_client,
):
    post = mixer.blend(
        'blog.Post',
        author=user,
        category=published_category,
    )
    published_category.delete()

    profile_response = user_client.get(f'/profile/{user.username}/')
    detail_response = user_client.get(f'/posts/{post.pk}/')

    assert profile_response.status_code == HTTPStatus.OK
    assert detail_response.status_code == HTTPStatus.OK
    assert 'без категории' in profile_response.content.decode().lower()
    assert 'без категории' in detail_response.content.decode().lower()
