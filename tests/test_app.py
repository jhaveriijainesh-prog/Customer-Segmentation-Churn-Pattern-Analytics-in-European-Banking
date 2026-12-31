import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest


APP_PATH = Path(__file__).resolve().parents[1] / "app.py"


class DashboardFilterTests(unittest.TestCase):
    def run_with_single_sidebar_values(self, values):
        app = AppTest.from_file(str(APP_PATH), default_timeout=30).run()
        self.assertEqual(len(app.multiselect), len(values))
        for widget, value in zip(app.multiselect, values):
            widget.set_value([value])
        return app.run()

    def test_single_value_per_filter_renders_matching_cohort(self):
        app = self.run_with_single_sidebar_values(
            [
                "France",
                "30-45",
                "Male",
                "High",
                "New (0-3)",
                "Zero balance",
                2,
            ]
        )
        app.selectbox[2].set_value("Inactive")
        app.selectbox[3].set_value("Yes")
        app.run()

        self.assertFalse(app.exception)
        self.assertEqual(app.metric[0].value, "33")
        self.assertEqual(app.metric[1].value, "2")
        self.assertEqual([tab.label for tab in app.tabs], [
            "Overview",
            "Segment analysis",
            "Financial profile",
        ])

    def test_empty_filter_intersection_explains_how_to_broaden_filters(self):
        app = self.run_with_single_sidebar_values(
            [
                "France",
                "30-45",
                "Female",
                "High",
                "Long-term (7-10)",
                "High positive balance",
                4,
            ]
        )

        self.assertFalse(app.exception)
        self.assertTrue(
            any(
                "No customers match all the selected sidebar filters." in warning.value
                for warning in app.warning
            )
        )
        self.assertTrue(
            any(
                "These filters are combined." in info.value
                for info in app.info
            )
        )


if __name__ == "__main__":
    unittest.main()
