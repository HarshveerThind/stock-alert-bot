# Stock Alert Bot

A small Python script that checks a product page with Selenium and sends an SMS through Twilio when the item appears to be in stock. The script is meant to be run manually on your own machine and is easy to customize for different products and selectors.

## Features

- Loads a product page using Selenium (headless Chrome)
- Checks for an "in stock" indicator (for example, an Add to Cart button)
- Sends a text message to your phone via Twilio with the product link
- Uses a .env file so you do not hard-code secrets in the script

## Tech Stack

- Python 3  
- Selenium WebDriver  
- Twilio Python SDK  
- Headless Chrome / Chromium  

## Setup

### 1. Install dependencies

pip install selenium twilio python-dotenv

### 2. Execute code

python arcteryx_stock_check.py
