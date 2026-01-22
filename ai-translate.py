#!/usr/bin/env python3
"""
ai-translate - A command-line utility for translating text using OpenAI API.

Usage:
    ai-translate [options] [input_file]

Examples:
    # Translate from stdin to stdout (default: en -> ru)
    echo "Hello, world!" | ai-translate

    # Translate a file
    ai-translate document.txt -o translated.txt

    # Specify languages
    ai-translate -s ru -t en document.txt

    # Use custom config file
    ai-translate -c my_config.conf document.txt
"""

import argparse
import configparser
import os
import sys
from pathlib import Path

from openai import OpenAI


def load_config(config_path: str | None) -> dict[str, str]:
    """Load configuration from file if it exists."""
    config = {}

    if config_path is None:
        config_path = "ai-translate.conf"

    config_file = Path(config_path)

    if config_file.exists():
        parser = configparser.ConfigParser()
        parser.read(config_file)

        if "openai" in parser:
            if "base_url" in parser["openai"]:
                config["base_url"] = parser["openai"]["base_url"]
            if "api_key" in parser["openai"]:
                config["api_key"] = parser["openai"]["api_key"]
            if "model" in parser["openai"]:
                config["model"] = parser["openai"]["model"]

    return config


def get_openai_client(config: dict[str, str]) -> OpenAI:
    """Create OpenAI client with configuration from environment or config file."""
    # Environment variables take precedence over config file
    base_url = os.environ.get("OPENAI_BASE_URL") or config.get("base_url")
    api_key = os.environ.get("OPENAI_API_KEY") or config.get("api_key")

    if not api_key:
        print(
            "Error: API key not found. Set OPENAI_API_KEY environment variable "
            "or add it to the config file.",
            file=sys.stderr,
        )
        sys.exit(1)

    client_kwargs = {"api_key": api_key}
    if base_url:
        client_kwargs["base_url"] = base_url

    return OpenAI(**client_kwargs)


def translate_text(
    client: OpenAI, text: str, source_lang: str, target_lang: str, model: str
) -> str:
    """Translate text using OpenAI API."""
    language_names = {
        "en": "English",
        "ru": "Russian",
        "de": "German",
        "fr": "French",
        "es": "Spanish",
        "it": "Italian",
        "pt": "Portuguese",
        "zh": "Chinese",
        "ja": "Japanese",
        "ko": "Korean",
        "ar": "Arabic",
        "hi": "Hindi",
        "tr": "Turkish",
        "pl": "Polish",
        "nl": "Dutch",
        "sv": "Swedish",
        "da": "Danish",
        "no": "Norwegian",
        "fi": "Finnish",
        "cs": "Czech",
        "uk": "Ukrainian",
        "he": "Hebrew",
        "th": "Thai",
        "vi": "Vietnamese",
        "id": "Indonesian",
    }

    source_name = language_names.get(source_lang, source_lang)
    target_name = language_names.get(target_lang, target_lang)

    system_prompt = (
        f"You are a professional translator. Translate the following text from "
        f"{source_name} to {target_name}. Preserve the original formatting, "
        f"including line breaks, paragraphs, and any markup. "
        f"Only output the translation, nothing else."
    )

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": text},
        ],
        temperature=0.3,
    )

    return response.choices[0].message.content or ""


def parse_args() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        prog="ai-translate",
        description="Translate text using OpenAI API",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  echo "Hello!" | ai-translate              # Translate from stdin (en -> ru)
  ai-translate file.txt                     # Translate file to stdout
  ai-translate -s ru -t en file.txt -o out.txt  # Russian to English
  ai-translate -c config.conf file.txt      # Use custom config
        """,
    )

    parser.add_argument(
        "input_file", nargs="?", help="Input file to translate (default: stdin)"
    )

    parser.add_argument(
        "-s",
        "--source",
        default="en",
        metavar="LANG",
        help="Source language code (default: en)",
    )

    parser.add_argument(
        "-t",
        "--target",
        default="ru",
        metavar="LANG",
        help="Target language code (default: ru)",
    )

    parser.add_argument(
        "-o", "--output", metavar="FILE", help="Output file (default: stdout)"
    )

    parser.add_argument(
        "-c",
        "--config",
        default="ai-translate.conf",
        metavar="FILE",
        help="Configuration file (default: ai-translate.conf)",
    )

    parser.add_argument(
        "-m",
        "--model",
        metavar="MODEL",
        help="OpenAI model to use (default: gpt-4o-mini or from config)",
    )

    return parser.parse_args()


def main() -> None:
    """Main entry point."""
    args = parse_args()

    # Load configuration
    config = load_config(args.config)

    # Determine model to use (CLI > env > config > default)
    model = (
        args.model
        or os.environ.get("OPENAI_MODEL")
        or config.get("model", "gpt-4o-mini")
    )

    # Create OpenAI client
    client = get_openai_client(config)

    # Read input text
    if args.input_file:
        input_path = Path(args.input_file)
        if not input_path.exists():
            print(f"Error: Input file '{args.input_file}' not found.", file=sys.stderr)
            sys.exit(1)
        text = input_path.read_text(encoding="utf-8")
    else:
        text = sys.stdin.read()

    if not text.strip():
        print("Error: No input text provided.", file=sys.stderr)
        sys.exit(1)

    # Translate
    try:
        translated = translate_text(
            client=client,
            text=text,
            source_lang=args.source,
            target_lang=args.target,
            model=model,
        )
    except Exception as e:
        print(f"Error during translation: {e}", file=sys.stderr)
        sys.exit(1)

    # Write output
    if args.output:
        output_path = Path(args.output)
        output_path.write_text(translated, encoding="utf-8")
    else:
        print(translated)


if __name__ == "__main__":
    main()
