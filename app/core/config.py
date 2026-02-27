import os
import tomllib
from typing import Any, Dict

from pydantic import BaseModel
from pydantic_settings import BaseSettings


def dict_deep_merge(dict1: Dict[str, Any], dict2: Dict[str, Any]) -> Dict[str, Any]:
    """将 dict2 合并到 dict1 中，遇到嵌套字典则递归合并"""
    result = dict1.copy()
    for key, value in dict2.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = dict_deep_merge(result[key], value)
        else:
            result[key] = value
    return result


class AppConfig(BaseModel):
    project_name: str | None = None
    version: str
    debug: bool = False


class DatabaseConfig(BaseModel):
    echo: bool
    host: str


class Settings(BaseSettings):
    app: AppConfig
    database: DatabaseConfig

    @classmethod
    def load_config_from_toml(cls, path: str = "config.toml") -> "Settings":
        # 1. 获取当前环境变量 APP_ENV，默认回退到 'local'
        env = os.getenv("APP_ENV", "local").lower()

        # 2. 读取 TOML 文件
        with open(path, "rb") as f:
            config = tomllib.load(f)

        # 3. 提取 `default` 基础配置 和 当前 `env` 配置
        default_config = config.get("default", {})
        env_config = config.get(env, {})

        if not env_config and env != "default":
            print(f"Environment '{env}' not found in the TOML configuration.")

        # 4. 合并配置，优先级：default > env
        merged_config = dict_deep_merge(default_config, env_config)

        return cls(**merged_config)


settings = Settings.load_config_from_toml()

print(settings)
