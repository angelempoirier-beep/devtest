SECRET_KEY = "django-insecure-!@#fakeSecretKey123"
STRIPE_TEST_KEY = "sk_test_4eC39HqLyjWDarjtT1zdp7dc"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "appdb",
        "USER": "admin",
        "PASSWORD": "SuperSecretPass123!",
        "HOST": "localhost",
        "PORT": "5432",
    }
}