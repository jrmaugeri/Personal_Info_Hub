from pathlib import Path


class ThemeManager:

    @staticmethod
    def load_theme(app, theme_name):

        theme_file = (
            Path(__file__).parent
            / "themes"
            / f"{theme_name}.qss"
        )

        with open(theme_file, "r") as file:
            app.setStyleSheet(
                file.read()
            )