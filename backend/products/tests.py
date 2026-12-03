from django.contrib.auth import get_user_model
from django.test import TestCase

from .index import ProductIndex
from .models import Product


class ProductIndexTests(TestCase):
    def test_owner_is_indexed_as_username(self):
        user = get_user_model()(username='alice')
        product = Product(user=user, title='Camera', content='Digital camera')
        index = ProductIndex(Product, client=None, settings={})

        record = index.get_raw_record(product)

        self.assertEqual(record['user'], 'alice')
