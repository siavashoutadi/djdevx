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
gained since the last run (preserving manual edits). Each factory also exposes
`create_batch` for multiple objects, and `UserFactory.create_superuser()` for an
admin user.

## Seeding data

Generate a seeding management command that uses the factories:

```bash
ddx create seed-command --model blog.Post
pixi run python manage.py app seed_all      # seed every model in the app
pixi run python manage.py app clean_all     # clear seeded data
```

## Conventions

- Every non-trivial behavior change gets a test.
- Use factories rather than fixtures.
- Name tests so the failure tells you what broke.
