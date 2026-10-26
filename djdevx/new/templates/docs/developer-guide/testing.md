# Testing

The project uses Django's built-in test runner together with
[factory_boy](https://factoryboy.readthedocs.io) for test data.

## Running tests

```bash
pixi run test                          # run the whole suite
pixi run python manage.py test users   # run a single app
pixi run python manage.py test users.tests.UserModelTests.test_create
```

## Where tests live

Django discovers tests in each app automatically. Add tests next to the app
they cover — either a single `tests.py`, or a `tests/` package for larger apps:

```
users/
├── tests.py            # or
├── tests/
│   ├── __init__.py
│   ├── test_models.py
│   └── test_views.py
```

## Factories

Use factory_boy factories instead of building model instances by hand.
Factories live in `<app>/factories.py`; `users/factories.py` ships with a
`UserFactory`:

```python
from users.factories import UserFactory


class UserModelTests(TestCase):
    def test_create(self):
        user = UserFactory.create(username="alice")
        self.assertEqual(user.username, "alice")
```

Generate or refresh factories for your models:

```bash
ddx create factory-boy --model blog.Post
```

Re-running the command refreshes existing factories with fields the model
gained since the last run, while preserving your manual edits. `create_batch`
(for bulk data) and `create_superuser` come from the same factory.

## Seeding data

Seed management commands are generated per app by factory_boy-backed commands:

```bash
ddx create seed-command --model blog.Post
pixi run python manage.py blog seed_all
pixi run python manage.py blog clean_all
```

Each app command exposes `seed_all`/`clean_all` plus a seed and clean
subcommand per model.

## Conventions

- Prefer factories over fixtures — they stay in sync with your models.
- Test behavior, not implementation details.
- Keep each test focused on one thing and give it a descriptive name.
