# Multi-Agent Framework - Use Case Examples

This document provides complete, ready-to-use examples for common use cases.

## Example 1: Web Scraping System

### project-plan.md
```markdown
# Project: E-commerce Price Monitor

## Agent 1: URL Collector
- Fetch product URLs from sitemap
- Filter active product pages
- Save URLs to queue

## Agent 2: Product Scraper
- Scrape product details from URLs
- Extract price, title, description
- Handle rate limiting

## Agent 3: Data Validator
- Validate scraped data
- Check for missing fields
- Flag suspicious prices

## Agent 4: Database Writer
- Save validated products to database
- Update existing records
- Log import statistics
```

### Custom Handlers
```python
import aiohttp
from bs4 import BeautifulSoup

async def scrape_handler(task: Task, agent: Agent) -> dict:
    """Scrape product data from URL"""
    url = extract_url_from_description(task.description)
    
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            html = await response.text()
            soup = BeautifulSoup(html, 'html.parser')
            
            product = {
                'title': soup.find('h1', class_='product-title').text,
                'price': soup.find('span', class_='price').text,
                'description': soup.find('div', class_='description').text
            }
            
    return product

async def validate_handler(task: Task, agent: Agent) -> dict:
    """Validate product data"""
    data = load_scraped_data()
    
    validated = []
    for item in data:
        if all(key in item for key in ['title', 'price', 'description']):
            validated.append(item)
    
    return {'valid': len(validated), 'total': len(data)}

async def database_handler(task: Task, agent: Agent) -> str:
    """Save to database"""
    import asyncpg
    
    data = load_validated_data()
    
    conn = await asyncpg.connect('postgresql://user:pass@localhost/db')
    
    for item in data:
        await conn.execute('''
            INSERT INTO products (title, price, description)
            VALUES ($1, $2, $3)
            ON CONFLICT (title) DO UPDATE
            SET price = $2, description = $3
        ''', item['title'], item['price'], item['description'])
    
    await conn.close()
    
    return f"Saved {len(data)} products"
```

---

## Example 2: Data Pipeline

### project-plan.md
```markdown
# Project: Customer Analytics Pipeline

## Agent 1: API Fetcher
- Fetch customer data from CRM API
- Fetch transaction data from payment API
- Fetch support tickets from helpdesk API

## Agent 2: Data Cleaner
- Remove duplicates
- Normalize phone numbers and emails
- Handle missing values

## Agent 3: Data Enricher
- Calculate customer lifetime value
- Segment customers by behavior
- Add geographic data

## Agent 4: Report Generator
- Generate customer insights report
- Create visualization charts
- Export to PDF and CSV
```

### Custom Handlers
```python
async def api_fetch_handler(task: Task, agent: Agent) -> dict:
    """Fetch data from various APIs"""
    api_map = {
        'CRM': 'https://api.crm.com/customers',
        'payment': 'https://api.payments.com/transactions',
        'helpdesk': 'https://api.helpdesk.com/tickets'
    }
    
    # Determine which API to call
    for key, url in api_map.items():
        if key.lower() in task.description.lower():
            async with aiohttp.ClientSession() as session:
                async with session.get(url, headers={'Authorization': 'Bearer TOKEN'}) as resp:
                    return await resp.json()
    
    return {}

async def clean_handler(task: Task, agent: Agent) -> dict:
    """Clean and normalize data"""
    import pandas as pd
    
    df = pd.read_json('raw_data.json')
    
    # Remove duplicates
    df = df.drop_duplicates(subset=['email'])
    
    # Normalize phone numbers
    df['phone'] = df['phone'].str.replace(r'\D', '', regex=True)
    
    # Handle missing values
    df['name'] = df['name'].fillna('Unknown')
    
    df.to_json('cleaned_data.json')
    
    return {'rows_cleaned': len(df)}

async def enrich_handler(task: Task, agent: Agent) -> dict:
    """Enrich data with calculations"""
    import pandas as pd
    
    df = pd.read_json('cleaned_data.json')
    
    # Calculate customer lifetime value
    df['ltv'] = df['total_purchases'] * df['avg_order_value']
    
    # Segment customers
    df['segment'] = pd.cut(df['ltv'], bins=[0, 100, 500, float('inf')],
                           labels=['Low', 'Medium', 'High'])
    
    df.to_json('enriched_data.json')
    
    return {'enriched_rows': len(df)}
```

---

## Example 3: File Processing System

### project-plan.md
```markdown
# Project: Document Processing Automation

## Agent 1: File Monitor
- Watch input directory for new files
- Identify file types (PDF, DOCX, TXT)
- Move files to processing queue

## Agent 2: PDF Processor
- Extract text from PDFs
- Extract metadata
- Save to structured format

## Agent 3: Document Analyzer
- Perform sentiment analysis
- Extract key entities
- Classify document type

## Agent 4: Archive Manager
- Move processed files to archive
- Generate processing report
- Clean up temporary files
```

### Custom Handlers
```python
from pathlib import Path
import shutil

async def monitor_handler(task: Task, agent: Agent) -> dict:
    """Monitor directory for new files"""
    input_dir = Path('input/')
    queue_dir = Path('queue/')
    
    files_moved = []
    for file in input_dir.glob('*'):
        if file.is_file():
            shutil.move(str(file), str(queue_dir / file.name))
            files_moved.append(file.name)
    
    return {'files_found': len(files_moved), 'files': files_moved}

async def pdf_handler(task: Task, agent: Agent) -> dict:
    """Process PDF files"""
    import PyPDF2
    
    queue_dir = Path('queue/')
    output_dir = Path('processed/')
    
    results = []
    for pdf_file in queue_dir.glob('*.pdf'):
        with open(pdf_file, 'rb') as f:
            reader = PyPDF2.PdfReader(f)
            text = ''
            for page in reader.pages:
                text += page.extract_text()
            
            # Save extracted text
            output_file = output_dir / f"{pdf_file.stem}.txt"
            output_file.write_text(text)
            
            results.append({
                'file': pdf_file.name,
                'pages': len(reader.pages),
                'output': str(output_file)
            })
    
    return {'processed': len(results), 'details': results}

async def analyze_handler(task: Task, agent: Agent) -> dict:
    """Analyze document content"""
    from textblob import TextBlob
    
    processed_dir = Path('processed/')
    
    analyses = []
    for txt_file in processed_dir.glob('*.txt'):
        text = txt_file.read_text()
        blob = TextBlob(text)
        
        analysis = {
            'file': txt_file.name,
            'sentiment': blob.sentiment.polarity,
            'word_count': len(blob.words),
            'entities': [str(np) for np in blob.noun_phrases[:10]]
        }
        analyses.append(analysis)
    
    return {'analyzed': len(analyses), 'results': analyses}

async def archive_handler(task: Task, agent: Agent) -> str:
    """Archive processed files"""
    processed_dir = Path('processed/')
    archive_dir = Path('archive/')
    archive_dir.mkdir(exist_ok=True)
    
    count = 0
    for file in processed_dir.glob('*'):
        shutil.move(str(file), str(archive_dir / file.name))
        count += 1
    
    return f"Archived {count} files"
```

---

## Example 4: Social Media Automation

### project-plan.md
```markdown
# Project: Social Media Content Publisher

## Agent 1: Content Creator
- Generate post ideas from trending topics
- Create engaging captions
- Select appropriate hashtags

## Agent 2: Image Generator
- Create branded graphics
- Resize for different platforms
- Add watermarks

## Agent 3: Scheduler
- Determine optimal posting times
- Queue posts for each platform
- Avoid duplicate content

## Agent 4: Publisher
- Post to Twitter
- Post to LinkedIn
- Post to Instagram
```

### Custom Handlers
```python
async def content_creator_handler(task: Task, agent: Agent) -> dict:
    """Generate social media content"""
    # Use AI API to generate content
    async with aiohttp.ClientSession() as session:
        async with session.post('https://api.openai.com/v1/chat/completions',
                               headers={'Authorization': 'Bearer API_KEY'},
                               json={
                                   'model': 'gpt-4',
                                   'messages': [{'role': 'user', 'content': 'Generate a social media post about...'}]
                               }) as resp:
            result = await resp.json()
            content = result['choices'][0]['message']['content']
    
    return {'content': content, 'hashtags': extract_hashtags(content)}

async def image_handler(task: Task, agent: Agent) -> dict:
    """Generate and process images"""
    from PIL import Image, ImageDraw, ImageFont
    
    # Create branded graphic
    img = Image.new('RGB', (1200, 630), color='#1DA1F2')
    draw = ImageDraw.Draw(img)
    
    # Add text
    font = ImageFont.truetype('arial.ttf', 60)
    draw.text((50, 250), "Your Brand Message", fill='white', font=font)
    
    # Save for different platforms
    img.save('twitter_post.png')
    img.resize((1080, 1080)).save('instagram_post.png')
    
    return {'images_created': 2}

async def publisher_handler(task: Task, agent: Agent) -> str:
    """Publish to social media"""
    import tweepy
    
    # Twitter example
    if 'twitter' in task.description.lower():
        auth = tweepy.OAuthHandler('API_KEY', 'API_SECRET')
        auth.set_access_token('ACCESS_TOKEN', 'ACCESS_SECRET')
        api = tweepy.API(auth)
        
        content = load_content()
        media = api.media_upload('twitter_post.png')
        api.update_status(status=content['text'], media_ids=[media.media_id])
        
        return "Posted to Twitter"
    
    return "Published"
```

---

## Example 5: Testing & QA Automation

### project-plan.md
```markdown
# Project: Automated Testing Suite

## Agent 1: Test Discoverer
- Scan codebase for test files
- Identify new or modified tests
- Categorize tests by type

## Agent 2: Unit Test Runner
- Execute unit tests
- Collect coverage data
- Generate test reports

## Agent 3: Integration Test Runner
- Start test environment
- Run integration tests
- Capture logs and screenshots

## Agent 4: Report Aggregator
- Combine all test results
- Generate HTML report
- Send notifications on failures
```

### Custom Handlers
```python
import subprocess

async def test_runner_handler(task: Task, agent: Agent) -> dict:
    """Run tests"""
    if 'unit' in task.description.lower():
        result = subprocess.run(['pytest', 'tests/unit/', '-v', '--cov'],
                              capture_output=True, text=True)
    else:
        result = subprocess.run(['pytest', 'tests/integration/', '-v'],
                              capture_output=True, text=True)
    
    return {
        'exit_code': result.returncode,
        'output': result.stdout,
        'errors': result.stderr
    }

async def report_handler(task: Task, agent: Agent) -> str:
    """Generate test report"""
    import json
    from jinja2 import Template
    
    # Load test results
    results = load_test_results()
    
    # Generate HTML report
    template = Template('''
    <html>
    <body>
        <h1>Test Results</h1>
        <p>Total: {{ total }}</p>
        <p>Passed: {{ passed }}</p>
        <p>Failed: {{ failed }}</p>
    </body>
    </html>
    ''')
    
    html = template.render(
        total=results['total'],
        passed=results['passed'],
        failed=results['failed']
    )
    
    Path('test_report.html').write_text(html)
    
    return "Report generated"
```

---

## Running These Examples

1. Copy the `project-plan.md` content to your file
2. Add the custom handlers to `run_agents.py`
3. Register the handlers with appropriate patterns
4. Run: `python run_agents.py`

## Tips for Creating Your Own Use Cases

1. **Define clear agent roles** - Each agent should have a specific responsibility
2. **Break down tasks** - Keep tasks atomic and focused
3. **Use descriptive task names** - They're used for handler matching
4. **Handle errors gracefully** - Return partial results when possible
5. **Log important events** - Use print statements or logging
6. **Test incrementally** - Start with one agent, then add more

## Need Help?

Check the [README.md](file:///C:/Users/USER/.gemini/antigravity/scratch/multi-agent-system/README.md) for more details on the framework API and best practices.
