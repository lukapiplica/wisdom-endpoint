# Cyber Wisdom API

<p align="center">
  <i>
    A lightweight FastAPI service that generates dynamic <b>"Cyber Sun Tzu"</b> quotes as SVG images. 
    <br> 
    Perfect for spicing up your GitHub Profile README with daily doses of digital wisdom.
  </i>
  <br><br>
  <img src="https://lukapiplica-cyber-wisdom-api.hf.space/quote.svg" alt="Cyber Quote">
</p>

## Features

- **Dynamic SVG Generation:** Quotes are rendered directly into an SVG, no static images needed.
- **GitHub Optimized:** Dark theme design that fits perfectly with GitHub's UI.
- **Auto-Refresh:** Every time the profile is loaded, a new piece of wisdom appears.
- **Docker Ready:** Optimized for easy deployment on Hugging Face Spaces or any Docker environment.

## How to use it on your profile

Simply add this Markdown line to your `README.md`:

```markdown
![Cyber Wisdom](https://lukapiplica-cyber-wisdom-api.hf.space/quote.svg)
```

## Installation & Self-Hosting

If you want to host your own version on Hugging Face Spaces:

1. Create a New Space: Choose the Docker SDK and Blank template.
2. Upload the Files:
   - **main.py**: The FastAPI backend logic.

   - **quotes.txt**: Your list of quotes (one per line).

   - **requirements.txt**: Python dependencies (fastapi, uvicorn).

   - **Dockerfile**: Configuration to run the container.

3. Configure the Port: Make sure your Dockerfile exposes port 7860.
4. Set to Public: Ensure the Space is public so GitHub can fetch the image.

## Local Development

To run it locally:

```shell
# Clone the repository
git clone https://github.com/lukapiplica/wisdom-endpoint.git

# Enter the project directory

cd wisdom-endpoint

# Install dependencies
pip install -r requirements.txt

# Start the server
uvicorn main:app --reload --port 7860
```

Access your SVG at: **http://localhost:7860/quote.svg**

## Configuration (Metadata)

To make it work on Hugging Face, your README.md must include this YAML header:

```yaml
---
title: Cyber Wisdom API
emoji: ⚡
colorFrom: green
colorTo: blue
sdk: docker
app_port: 7860
---
```

## License

This project is licensed under the MIT License - feel free to use, modify, and distribute it!
