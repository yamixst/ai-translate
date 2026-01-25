# ai-translate

A command-line utility for translating text using OpenAI API.

## Installation

Using [uv](https://github.com/astral-sh/uv):

```bash
cd ai-translate
uv sync
```

Or install with pip:

```bash
pip install -e .
```

## Configuration

The utility reads configuration from the following sources (in order of priority):

1. **Environment variables** (highest priority):
   - `OPENAI_API_KEY` - Your OpenAI API key
   - `OPENAI_BASE_URL` - Custom API base URL (optional)

2. **Configuration file** (`ai-translate.conf` by default):
   ```ini
   [openai]
   api_key = sk-your-api-key-here
   base_url = https://api.openai.com/v1
   model = gpt-4o-mini
   ```

## Usage

### Basic usage

Translate from English to Russian (default):

```bash
echo "Hello, world!" | ai-translate
```

### Translate a file

```bash
ai-translate document.txt -o translated.txt
```

### Specify languages

Use ISO 639-1 two-letter language codes:

```bash
# Russian to English
ai-translate -s ru -t en document.txt

# German to French
ai-translate -s de -t fr document.txt
```

### Use custom config file

```bash
ai-translate -c my_config.conf document.txt
```

### Specify model

```bash
ai-translate -m gpt-4o document.txt
```

## Command-line options

| Option | Description | Default |
|--------|-------------|---------|
| `input_file` | Input file to translate | stdin |
| `-s`, `--source` | Source language code | `en` |
| `-t`, `--target` | Target language code | `ru` |
| `-o`, `--output` | Output file | stdout |
| `-c`, `--config` | Configuration file path | `ai-translate.conf` |
| `-m`, `--model` | OpenAI model to use | `gpt-4o-mini` |

## Supported languages

The utility supports any language that the OpenAI model can handle. Common language codes:

- `en` - English
- `ru` - Russian
- `de` - German
- `fr` - French
- `es` - Spanish
- `it` - Italian
- `pt` - Portuguese
- `zh` - Chinese
- `ja` - Japanese
- `ko` - Korean
- `uk` - Ukrainian
- `pl` - Polish
- `nl` - Dutch
- `ar` - Arabic
- `hi` - Hindi
- `tr` - Turkish

## Examples

```bash
# Translate clipboard content (Linux with xclip)
xclip -o | ai-translate | xclip -selection clipboard

# Translate multiple files
for f in *.txt; do ai-translate "$f" -o "translated_$f"; done

# Use with DeepSeek or other OpenAI-compatible APIs
OPENAI_BASE_URL=https://api.deepseek.com/v1 OPENAI_API_KEY=sk-xxx ai-translate file.txt
```

## License

MIT
