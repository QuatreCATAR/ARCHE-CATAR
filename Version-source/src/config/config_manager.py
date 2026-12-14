import json


CONFIG_FILE = "config.json"


class ConfigManager:

    @staticmethod
    def load():

        with open(
            CONFIG_FILE,
            "r",
            encoding="utf-8"
        ) as f:

            return json.load(f)

    @staticmethod
    def save(config):

        with open(
            CONFIG_FILE,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                config,
                f,
                indent=4,
                ensure_ascii=False
            )

    @staticmethod
    def enable_llm():

        config = ConfigManager.load()

        config["use_llm"] = True

        ConfigManager.save(config)

    @staticmethod
    def disable_llm():

        config = ConfigManager.load()

        config["use_llm"] = False

        ConfigManager.save(config)
