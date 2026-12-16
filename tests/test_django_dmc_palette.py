import django
from django.conf import settings
from django.core.exceptions import ValidationError
from django.template import Context, Template
from django.test import SimpleTestCase

if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY="test-only-key",
        INSTALLED_APPS=["django_dmc_palette"],
        TEMPLATES=[
            {
                "BACKEND": "django.template.backends.django.DjangoTemplates",
                "APP_DIRS": True,
                "OPTIONS": {"context_processors": []},
            }
        ],
    )
    django.setup()

from django_dmc_palette import THIRD_PARTY_NOTICE, all_colors, calculate_fabric_size, nearest_colors
from django_dmc_palette.validators import (
    validate_dmc_code,
    validate_fabric_count,
    validate_hex_color,
)


class DjangoDmcPaletteTests(SimpleTestCase):
    def test_dataset_and_attribution(self):
        self.assertEqual(len(all_colors()), 454)
        self.assertIn("Copyright (c) 2018 Paul Makes Stuff", THIRD_PARTY_NOTICE)

    def test_validators(self):
        validate_dmc_code("310")
        validate_dmc_code("B5200")
        validate_dmc_code("ecru")
        with self.assertRaises(ValidationError):
            validate_dmc_code("99999")

        validate_hex_color("#22407a")
        validate_hex_color("fff")
        with self.assertRaises(ValidationError):
            validate_hex_color("not-hex")

        validate_fabric_count(14)
        validate_fabric_count("28")
        with self.assertRaises(ValidationError):
            validate_fabric_count(15)

    def test_parity_with_core_math(self):
        m = nearest_colors("#22407a", limit=1, metric="ciede2000")[0]
        self.assertEqual(m.code, "336")
        self.assertAlmostEqual(m.delta_e, 2.1603, places=4)
        fab = calculate_fabric_size(100, 120, 14, 1, 3.0, "in")
        self.assertAlmostEqual(fab.floss_meters, 42.048703, places=5)
        self.assertEqual(fab.skeins, 6)

    def test_dmc_swatch_tag_zero_links(self):
        tpl = Template('{% load dmc_palette_tags %}{% dmc_swatch "336" %}')
        html = tpl.render(Context())
        self.assertIn("DMC 336", html)
        self.assertIn("Navy Blue", html)
        self.assertNotIn("<a ", html.lower())
        self.assertNotIn("http://", html.lower())
        self.assertNotIn("https://", html.lower())

    def test_dmc_nearest_floss_tag_zero_links(self):
        tpl = Template('{% load dmc_palette_tags %}{% dmc_nearest_floss "#22407a" limit=3 %}')
        html = tpl.render(Context())
        self.assertIn("DMC 336", html)
        self.assertIn("Paul Makes Stuff", html)
        self.assertNotIn("<a ", html.lower())
        self.assertNotIn("http://", html.lower())
        self.assertNotIn("https://", html.lower())

    def test_fabric_size_card_tag_zero_links(self):
        tpl = Template('{% load dmc_palette_tags %}{% fabric_size_card width=100 height=120 count=14 over=1 margin=3 unit="in" %}')
        html = tpl.render(Context())
        self.assertIn("7.1 &times; 8.6 in", html)
        self.assertIn("13.1 &times; 14.6 in", html)
        self.assertIn("6 skeins", html)
        self.assertNotIn("<a ", html.lower())
        self.assertNotIn("http://", html.lower())
        self.assertNotIn("https://", html.lower())

    def test_xss_escaping_in_template_tag(self):
        tpl = Template('{% load dmc_palette_tags %}{% dmc_swatch "<script>alert(1)</script>" %}')
        html = tpl.render(Context())
        self.assertNotIn("<script>", html)
        self.assertIn("&lt;script&gt;", html)
